#!/usr/bin/env python3
"""
Migration Evaluator to AWS Calculator Bulk Import Converter - Fixed Version

This tool properly fills the AWS Calculator template by preserving the template
structure and filling data in the correct rows/columns.
"""

import pandas as pd
import argparse
import sys
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any
import re
import openpyxl
from openpyxl import load_workbook
from datetime import datetime
import os

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class METoAWSConverterFixed:
    """Converts Migration Evaluator data to AWS Calculator by filling the template."""
    
    def __init__(self, purchasing_option: str = "On-Demand"):
        self.migration_data = None
        self.template_file_path = None
        self.purchasing_option = purchasing_option
        self.final_output_path = None
        
    def load_migration_data(self, file_path: str, sheet_name: str = 'Shared Tenancy Data') -> bool:
        """Load migration evaluator Excel data."""
        try:
            # Read the specified sheet with proper header handling
            df = pd.read_excel(file_path, sheet_name=sheet_name, header=0)
            
            # The first row contains the actual column names
            actual_headers = df.iloc[0].tolist()
            df.columns = actual_headers
            
            # Remove the header row from data and clean up
            self.migration_data = df.iloc[1:].reset_index(drop=True)
            self.migration_data = self.migration_data.dropna(subset=['Server Name/ID'])
            
            logger.info(f"✓ Loaded {len(self.migration_data)} servers from '{sheet_name}' sheet")
            
            # Validate required columns
            required_cols = ['Server Name/ID', 'Operating System', 'EC2 Instance', 'AWS Region']
            missing_cols = [col for col in required_cols if col not in self.migration_data.columns]
            
            if missing_cols:
                logger.error(f"Missing required columns: {missing_cols}")
                return False
                
            return True
            
        except Exception as e:
            logger.error(f"Error loading migration data: {e}")
            return False
    
    def load_template_structure(self, file_path: str) -> bool:
        """Load and understand the AWS template structure."""
        try:
            self.template_file_path = file_path
            
            # Read the Inputs sheet to understand the structure
            df = pd.read_excel(file_path, sheet_name='Inputs', header=2)  # Headers are in row 2 (0-indexed)
            
            logger.info(f"✓ Template structure loaded with columns: {list(df.columns)}")
            return True
            
        except Exception as e:
            logger.error(f"Error loading template structure: {e}")
            return False
    
    def map_operating_system(self, os_value: str) -> str:
        """Map migration OS to AWS Calculator OS format."""
        if pd.isna(os_value):
            return "Linux"
        
        os_lower = str(os_value).lower()
        if 'windows' in os_lower:
            return "Windows Server"
        elif any(linux_os in os_lower for linux_os in ['linux', 'rhel', 'centos', 'ubuntu', 'amazon']):
            return "Linux"
        else:
            return "Linux"  # Default
    
    def map_instance_type(self, instance_value: str) -> str:
        """Extract and validate instance type from migration data."""
        if pd.isna(instance_value):
            return "t3.micro"
        
        instance_str = str(instance_value).strip()
        # AWS instance type pattern: family + generation + size
        if re.match(r'^[a-z]\d+[a-z]*\.[a-z0-9]+$', instance_str):
            return instance_str
        else:
            logger.warning(f"Invalid instance type format: {instance_str}, using t3.micro")
            return "t3.micro"
    
    def map_region(self, region_value: str) -> str:
        """Map migration region to proper AWS region format."""
        if pd.isna(region_value):
            return "us-east-1"
        
        region_str = str(region_value).lower()
        
        # Government regions
        if 'gov' in region_str:
            if 'west' in region_str:
                return "us-gov-west-1"
            elif 'east' in region_str:
                return "us-gov-east-1"
            else:
                return "us-gov-west-1"  # Default gov region
        
        # Commercial regions
        elif 'west' in region_str:
            if '1' in region_str:
                return "us-west-1"
            else:
                return "us-west-2"
        elif 'east' in region_str:
            if '2' in region_str:
                return "us-east-2"
            else:
                return "us-east-1"
        else:
            return "us-east-1"  # Default
    
    def get_storage_amount(self, row: pd.Series) -> int:
        """Extract storage amount from migration data."""
        storage_cols = ['Modelled Storage (GB)', 'Storage (GB)', 'Disk Space (GB)']
        
        for col in storage_cols:
            if col in row and pd.notna(row[col]):
                try:
                    return max(int(float(row[col])), 8)  # Minimum 8GB
                except (ValueError, TypeError):
                    continue
        
        return 100  # Default 100GB
    
    def convert_and_fill_template(self, output_path: str) -> bool:
        """Convert data and fill the AWS template properly."""
        try:
            # Create outputs directory if it doesn't exist
            outputs_dir = Path("outputs")
            outputs_dir.mkdir(exist_ok=True)
            
            # Generate timestamp prefix
            timestamp = datetime.now().strftime("%Y%m%d_%H%M")
            
            # Extract filename and add timestamp prefix
            original_filename = Path(output_path).name
            timestamped_filename = f"{timestamp}_{original_filename}"
            final_output_path = outputs_dir / timestamped_filename
            
            logger.info(f"Output will be saved to: {final_output_path}")
            
            # Load the template workbook
            wb = load_workbook(self.template_file_path)
            ws = wb['Inputs']
            
            # Clear existing sample data (rows 4 and 5, which are 0-indexed as 3 and 4)
            for row_idx in range(4, 1000):  # Clear up to row 1000
                for col_idx in range(1, 18):  # Columns A to Q
                    ws.cell(row=row_idx, column=col_idx).value = None
            
            # Fill with migration data starting from row 4 (1-indexed)
            for idx, row in self.migration_data.iterrows():
                excel_row = idx + 4  # Start from row 4 (1-indexed)
                
                if excel_row > 1003:  # AWS template limit
                    logger.warning(f"Reached AWS template limit of 1000 rows, stopping at row {idx}")
                    break
                
                # Column A: Row number (optional)
                ws.cell(row=excel_row, column=1).value = idx + 1
                
                # Column B: Group name
                env = row.get('Environment', 'Production')
                group_name = f"{env}_Servers" if pd.notna(env) else "Production_Servers"
                ws.cell(row=excel_row, column=2).value = group_name
                
                # Column C: Description
                server_name = row.get('Server Name/ID', f'Server_{idx+1}')
                description = f"Migrated server: {server_name}"
                ws.cell(row=excel_row, column=3).value = description
                
                # Column D: AWS Region
                region = self.map_region(row.get('AWS Region'))
                ws.cell(row=excel_row, column=4).value = region
                
                # Column E: Operating System
                os_mapped = self.map_operating_system(row.get('Operating System'))
                ws.cell(row=excel_row, column=5).value = os_mapped
                
                # Column F: Instance Type
                instance_type = self.map_instance_type(row.get('EC2 Instance'))
                ws.cell(row=excel_row, column=6).value = instance_type
                
                # Column G: Tenancy
                ws.cell(row=excel_row, column=7).value = "Shared Instances"
                
                # Column H: Number of Instances
                ws.cell(row=excel_row, column=8).value = 1
                
                # Column I: Assumed Usage (leave empty for AWS to calculate)
                ws.cell(row=excel_row, column=9).value = None
                
                # Column J: Usage Type
                ws.cell(row=excel_row, column=10).value = "Always On"
                
                # Column K: Purchasing Option
                ws.cell(row=excel_row, column=11).value = self.purchasing_option
                
                # Column L: Storage Type
                ws.cell(row=excel_row, column=12).value = "General Purpose SSD (gp3)"
                
                # Column M: Storage amount per Instance (GB)
                storage_amount = self.get_storage_amount(row)
                ws.cell(row=excel_row, column=13).value = storage_amount
                
                # Column N: Provisioning IOPS per instance
                ws.cell(row=excel_row, column=14).value = 3000  # Default for gp3
                
                # Column O: EBS Throughput per Instance (Mbps)
                ws.cell(row=excel_row, column=15).value = 125  # Default for gp3
                
                # Column P: Snapshot Frequency
                ws.cell(row=excel_row, column=16).value = "Daily"
                
                # Column Q: EBS Snapshot amount per Instance
                snapshot_amount = max(int(storage_amount * 0.1), 10)  # 10% of storage, min 10GB
                ws.cell(row=excel_row, column=17).value = snapshot_amount
            
            # Save the filled template
            wb.save(final_output_path)
            logger.info(f"✓ Template filled and saved: {final_output_path}")
            
            # Store the final path for reporting
            self.final_output_path = str(final_output_path)
            
            return True
            
        except Exception as e:
            logger.error(f"Error filling template: {e}")
            return False
    
    def generate_summary_report(self) -> str:
        """Generate a summary report of the conversion."""
        if self.migration_data is None:
            return "No data to summarize"
        
        report = []
        report.append("=== CONVERSION SUMMARY ===")
        report.append(f"Total servers to convert: {len(self.migration_data)}")
        report.append(f"Purchasing option: {self.purchasing_option}")
        
        # OS breakdown
        if 'Operating System' in self.migration_data.columns:
            os_counts = self.migration_data['Operating System'].value_counts()
            report.append(f"\nOperating Systems:")
            for os, count in os_counts.items():
                mapped_os = self.map_operating_system(os)
                report.append(f"  - {os} → {mapped_os}: {count}")
        
        # Region breakdown
        if 'AWS Region' in self.migration_data.columns:
            region_counts = self.migration_data['AWS Region'].value_counts()
            report.append(f"\nAWS Regions:")
            for region, count in region_counts.items():
                mapped_region = self.map_region(region)
                report.append(f"  - {region} → {mapped_region}: {count}")
        
        # Instance type breakdown
        if 'EC2 Instance' in self.migration_data.columns:
            instance_counts = self.migration_data['EC2 Instance'].value_counts()
            report.append(f"\nTop Instance Types:")
            for instance, count in list(instance_counts.items())[:5]:
                report.append(f"  - {instance}: {count}")
        
        return "\n".join(report)


def main():
    parser = argparse.ArgumentParser(
        description="Convert Migration Evaluator output to AWS Calculator by filling template",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic conversion with On-Demand pricing
  python me_to_aws_calculator.py -i migration_data.xlsx -t aws_template.xlsx -o aws_bulk_import.xlsx
  # Output: ./outputs/20231223_1430_aws_bulk_import.xlsx
  
  # With 1-year No Upfront Compute Savings Plan
  python me_to_aws_calculator.py -i migration_data.xlsx -t aws_template.xlsx -o savings_plan.xlsx --purchasing-option "1 Yr No Upfront Compute Savings Plan"
  # Output: ./outputs/20231223_1430_savings_plan.xlsx
  
  # With custom sheet name and savings plan
  python me_to_aws_calculator.py -i data.xlsx -t template.xlsx -o mixed_tenancy.xlsx --migration-sheet "Mixed Tenancy Data" --purchasing-option "1 Yr No Upfront Compute Savings Plan"
  # Output: ./outputs/20231223_1430_mixed_tenancy.xlsx
        """
    )
    
    parser.add_argument(
        "-i", "--input", 
        required=True,
        help="Migration Evaluator Excel file path"
    )
    parser.add_argument(
        "-t", "--template",
        required=True, 
        help="AWS Calculator bulk import template file path"
    )
    parser.add_argument(
        "-o", "--output",
        required=True,
        help="Output filename (will be saved in ./outputs/ with timestamp prefix)"
    )
    parser.add_argument(
        "--migration-sheet",
        default="Shared Tenancy Data",
        help="Sheet name in migration file (default: 'Shared Tenancy Data')"
    )
    parser.add_argument(
        "--analyze-only",
        action="store_true",
        help="Only analyze data structure without conversion"
    )
    parser.add_argument(
        "--purchasing-option",
        default="On-Demand",
        choices=[
            "On-Demand",
            "1 Yr No Upfront Compute Savings Plan",
            "1 Yr Partial Upfront Compute Savings Plan", 
            "1 Yr All Upfront Compute Savings Plan",
            "3 Yr No Upfront Compute Savings Plan",
            "3 Yr Partial Upfront Compute Savings Plan",
            "3 Yr All Upfront Compute Savings Plan",
            "1 Yr No Upfront Standard Reserved Instances Plan",
            "1 Yr Partial Upfront Standard Reserved Instances Plan",
            "1 Yr All Upfront Standard Reserved Instances Plan",
            "3 Yr No Upfront Standard Reserved Instances Plan", 
            "3 Yr Partial Upfront Standard Reserved Instances Plan",
            "3 Yr All Upfront Standard Reserved Instances Plan"
        ],
        help="AWS purchasing option (default: On-Demand)"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    print("🚀 Migration Evaluator to AWS Calculator Converter (Template Filler)")
    print("=" * 70)
    
    # Initialize converter
    converter = METoAWSConverterFixed(purchasing_option=args.purchasing_option)
    
    # Load migration data
    print(f"📊 Loading migration data from: {args.input}")
    if not converter.load_migration_data(args.input, args.migration_sheet):
        sys.exit(1)
    
    # Load template structure
    print(f"📋 Loading AWS template from: {args.template}")
    if not converter.load_template_structure(args.template):
        sys.exit(1)
    
    # Generate summary
    summary = converter.generate_summary_report()
    print(f"\n{summary}")
    
    if args.analyze_only:
        print("\n📈 Analysis complete - no conversion performed")
        return
    
    try:
        # Fill template with data
        print("🔄 Filling AWS template with migration data...")
        if not converter.convert_and_fill_template(args.output):
            sys.exit(1)
        
        print(f"\n✅ Template filled successfully!")
        print(f"📁 Output file: {converter.final_output_path}")
        print(f"📊 Ready for import into AWS Calculator")
        print(f"\n💡 Next steps:")
        print(f"   1. Open AWS Pricing Calculator")
        print(f"   2. Go to EC2 service")
        print(f"   3. Click 'Bulk Import'")
        print(f"   4. Upload: {converter.final_output_path}")
        
    except Exception as e:
        logger.error(f"❌ Conversion failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()