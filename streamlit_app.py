#!/usr/bin/env python3
"""
Migration Evaluator to AWS Calculator Converter - Streamlit Web App

A user-friendly web interface for converting Migration Evaluator output 
to AWS Calculator bulk import format.
"""

import streamlit as st
import pandas as pd
import tempfile
import os
from pathlib import Path
from datetime import datetime
import zipfile
import io

# Import our converter class
from me_to_aws_calculator import METoAWSConverterFixed

# Configure Streamlit page
st.set_page_config(
    page_title="Migration Evaluator to AWS Calculator Converter",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    st.title("🚀 Migration Evaluator to AWS Calculator Converter")
    st.markdown("Convert your Migration Evaluator Excel files to AWS Calculator bulk import format")
    
    # Sidebar for configuration
    st.sidebar.header("⚙️ Configuration")
    
    # Purchasing option selection
    purchasing_options = [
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
    ]
    
    purchasing_option = st.sidebar.selectbox(
        "💰 AWS Purchasing Strategy",
        purchasing_options,
        index=1,  # Default to 1 Yr No Upfront Compute Savings Plan
        help="Choose the AWS purchasing strategy for cost optimization"
    )
    
    # Migration sheet selection
    migration_sheet = st.sidebar.text_input(
        "📊 Migration Sheet Name",
        value="Shared Tenancy Data",
        help="Name of the sheet in your Migration Evaluator file"
    )
    
    # Output filename
    output_filename = st.sidebar.text_input(
        "📁 Output Filename",
        value="aws_bulk_import.xlsx",
        help="Name for the output file (will be timestamped automatically)"
    )
    
    # Main content area
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("📤 Upload Migration Evaluator File")
        migration_file = st.file_uploader(
            "Choose your Migration Evaluator Excel file",
            type=['xlsx', 'xls'],
            help="Upload the Excel file exported from Migration Evaluator"
        )
        
        if migration_file:
            st.success(f"✅ Migration file uploaded: {migration_file.name}")
            
            # Show file info
            with st.expander("📋 File Information"):
                try:
                    # Read Excel file to show sheets
                    excel_file = pd.ExcelFile(migration_file)
                    st.write(f"**File size:** {len(migration_file.getvalue()) / 1024 / 1024:.2f} MB")
                    st.write(f"**Available sheets:** {', '.join(excel_file.sheet_names)}")
                    
                    # Preview data if possible
                    if migration_sheet in excel_file.sheet_names:
                        df_preview = pd.read_excel(migration_file, sheet_name=migration_sheet, nrows=5)
                        st.write(f"**Preview of '{migration_sheet}' sheet:**")
                        st.dataframe(df_preview)
                    else:
                        st.warning(f"Sheet '{migration_sheet}' not found. Available sheets: {', '.join(excel_file.sheet_names)}")
                        
                except Exception as e:
                    st.error(f"Error reading file: {str(e)}")
    
    with col2:
        st.header("📋 Upload AWS Calculator Template")
        template_file = st.file_uploader(
            "Choose your AWS Calculator bulk import template",
            type=['xlsx'],
            help="Upload the official AWS Calculator bulk import template"
        )
        
        if template_file:
            st.success(f"✅ Template file uploaded: {template_file.name}")
            
            # Show template info
            with st.expander("📋 Template Information"):
                try:
                    excel_file = pd.ExcelFile(template_file)
                    st.write(f"**File size:** {len(template_file.getvalue()) / 1024 / 1024:.2f} MB")
                    st.write(f"**Available sheets:** {', '.join(excel_file.sheet_names)}")
                    
                    if 'Inputs' in excel_file.sheet_names:
                        st.write("**Template validation:** ✅ Valid AWS Calculator template detected")
                    else:
                        st.warning("⚠️ This may not be a valid AWS Calculator template")
                        
                except Exception as e:
                    st.error(f"Error reading template: {str(e)}")
    
    # Conversion section
    st.header("🔄 Convert Files")
    
    if migration_file and template_file:
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            if st.button("🚀 Convert to AWS Calculator Format", type="primary", use_container_width=True):
                convert_files(migration_file, template_file, purchasing_option, migration_sheet, output_filename)
    else:
        st.info("👆 Please upload both files to enable conversion")
    
    # Information section
    st.header("ℹ️ About This Tool")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("✅ Features")
        st.markdown("""
        - **Template Preservation**: Uses original AWS template
        - **Automatic Mapping**: Converts server specs to AWS instances
        - **Cost Optimization**: Multiple purchasing strategies
        - **Bulk Processing**: Handles 1000+ servers
        - **Timestamped Output**: Organized file management
        """)
    
    with col2:
        st.subheader("📊 Supported Data")
        st.markdown("""
        - **Migration Evaluator**: DHS-style ME outputs
        - **Operating Systems**: Windows & Linux detection
        - **Regions**: Government & Commercial AWS regions
        - **Instance Types**: All AWS EC2 instance families
        - **Storage**: EBS volume configuration
        """)
    
    with col3:
        st.subheader("💰 Cost Strategies")
        st.markdown("""
        - **On-Demand**: Pay-as-you-go pricing
        - **Savings Plans**: 1-3 year commitments
        - **Reserved Instances**: Traditional reservations
        - **Payment Options**: No/Partial/All upfront
        - **Flexible Terms**: Choose commitment level
        """)

def convert_files(migration_file, template_file, purchasing_option, migration_sheet, output_filename):
    """Convert the uploaded files using the converter."""
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # Create temporary files
        with tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx') as tmp_migration:
            tmp_migration.write(migration_file.getvalue())
            tmp_migration_path = tmp_migration.name
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.xlsx') as tmp_template:
            tmp_template.write(template_file.getvalue())
            tmp_template_path = tmp_template.name
        
        progress_bar.progress(20)
        status_text.text("📊 Loading migration data...")
        
        # Initialize converter
        converter = METoAWSConverterFixed(purchasing_option=purchasing_option)
        
        # Load migration data
        if not converter.load_migration_data(tmp_migration_path, migration_sheet):
            st.error("❌ Failed to load migration data. Please check the file and sheet name.")
            return
        
        progress_bar.progress(40)
        status_text.text("📋 Loading AWS template...")
        
        # Load template
        if not converter.load_template_structure(tmp_template_path):
            st.error("❌ Failed to load AWS template. Please check the template file.")
            return
        
        progress_bar.progress(60)
        status_text.text("🔄 Converting data...")
        
        # Convert and fill template
        if not converter.convert_and_fill_template(output_filename):
            st.error("❌ Failed to convert data. Please check the input files.")
            return
        
        progress_bar.progress(80)
        status_text.text("💾 Preparing download...")
        
        # Read the generated file
        output_path = Path(converter.final_output_path)
        
        with open(output_path, 'rb') as f:
            output_data = f.read()
        
        progress_bar.progress(100)
        status_text.text("✅ Conversion completed!")
        
        # Display summary
        summary = converter.generate_summary_report()
        
        st.success("🎉 Conversion completed successfully!")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Conversion Summary")
            st.text(summary)
        
        with col2:
            st.subheader("📁 Download Result")
            st.download_button(
                label="⬇️ Download AWS Calculator File",
                data=output_data,
                file_name=output_path.name,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                type="primary",
                use_container_width=True
            )
            
            st.info(f"**File:** {output_path.name}")
            st.info(f"**Size:** {len(output_data) / 1024:.1f} KB")
            st.info(f"**Purchasing:** {purchasing_option}")
        
        # Next steps
        st.subheader("🎯 Next Steps")
        st.markdown("""
        1. **Download** the converted file using the button above
        2. **Open** [AWS Pricing Calculator](https://calculator.aws/)
        3. **Navigate** to EC2 service
        4. **Click** "Bulk Import" 
        5. **Upload** your downloaded file
        6. **Review** and adjust the cost estimates as needed
        """)
        
        # Cleanup temporary files
        os.unlink(tmp_migration_path)
        os.unlink(tmp_template_path)
        
    except Exception as e:
        st.error(f"❌ Conversion failed: {str(e)}")
        progress_bar.empty()
        status_text.empty()

def show_help():
    """Show help information."""
    st.header("❓ Help & Instructions")
    
    with st.expander("📤 How to Upload Files"):
        st.markdown("""
        **Migration Evaluator File:**
        - Export your data from Migration Evaluator as Excel (.xlsx)
        - Ensure it contains server inventory with specifications
        - Default sheet name is "Shared Tenancy Data"
        
        **AWS Calculator Template:**
        - Download from AWS Pricing Calculator
        - Go to EC2 service → Bulk Import → Download Template
        - Use the latest template version
        """)
    
    with st.expander("⚙️ Configuration Options"):
        st.markdown("""
        **Purchasing Strategy:**
        - **On-Demand**: No commitment, pay-as-you-go
        - **Savings Plans**: 1-3 year commitments with significant savings
        - **Reserved Instances**: Traditional reservation model
        
        **Payment Options:**
        - **No Upfront**: Pay monthly, lower savings
        - **Partial Upfront**: Pay some upfront, better savings
        - **All Upfront**: Pay everything upfront, maximum savings
        """)
    
    with st.expander("🔧 Troubleshooting"):
        st.markdown("""
        **Common Issues:**
        - **Sheet not found**: Check the migration sheet name
        - **Invalid template**: Ensure you're using AWS Calculator template
        - **Large files**: Files over 50MB may take longer to process
        - **Missing columns**: Verify your ME export has required fields
        
        **Required Columns in Migration Data:**
        - Server Name/ID
        - Operating System
        - EC2 Instance
        - AWS Region
        """)

if __name__ == "__main__":
    # Add help section to sidebar
    with st.sidebar:
        st.markdown("---")
        if st.button("❓ Help & Instructions"):
            show_help()
        
        st.markdown("---")
        st.markdown("### 🔗 Useful Links")
        st.markdown("[AWS Pricing Calculator](https://calculator.aws/)")
        st.markdown("[AWS EC2 Instance Types](https://aws.amazon.com/ec2/instance-types/)")
        st.markdown("[AWS Savings Plans](https://aws.amazon.com/savingsplans/)")
    
    main()