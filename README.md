# 🚀 Migration Evaluator to AWS Calculator Converter

A user-friendly tool that converts Migration Evaluator Excel output files to AWS Calculator bulk import format, making it easy to estimate AWS costs for your migration projects.

[![GitHub release](https://img.shields.io/github/release/YOUR_USERNAME/YOUR_REPO_NAME.svg)](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/releases)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

## ✨ Features

- **Easy Web Interface**: Simple drag-and-drop file upload with Streamlit
- **Automatic Mapping**: Intelligent mapping of server specifications to AWS instance types
- **Multiple Purchasing Options**: Support for On-Demand, Reserved Instances, and Savings Plans
- **Bulk Import Ready**: Generates files ready for AWS Calculator bulk import
- **Cross-Platform**: Works on Windows, macOS, and Linux
- **No Cloud Required**: Runs entirely on your local machine

## 📥 Download & Installation

### Method 1: Download ZIP (Easiest)

1. **Download the project**:
   - Go to [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME)
   - Click the green **"Code"** button
   - Select **"Download ZIP"**
   - Extract the ZIP file to your desired location

2. **Navigate to the project folder**:
   ```bash
   cd YOUR_REPO_NAME-main
   ```

### Method 2: Git Clone (Recommended for developers)

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Navigate to the project folder
cd YOUR_REPO_NAME
```

### Method 3: Download Latest Release

1. Go to [Releases](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/releases)
2. Download the latest release ZIP file
3. Extract and navigate to the folder

## 📋 Prerequisites

- **Python 3.8+** (Python 3.9+ recommended)
- **4GB RAM** minimum
- **Modern web browser** (Chrome, Firefox, Safari, Edge)

## 🐍 Python Installation

### macOS Setup

**Option 1: Using Homebrew (Recommended)**
```bash
# Install Homebrew if you don't have it
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python

# Verify installation
python3 --version
```

**Option 2: Download from Python.org**
1. Visit [python.org/downloads](https://www.python.org/downloads/)
2. Download Python 3.9+ for macOS
3. Run the installer and follow the prompts
4. Open Terminal and verify: `python3 --version`

### Windows Setup

**Option 1: Download from Python.org (Recommended)**
1. Visit [python.org/downloads](https://www.python.org/downloads/)
2. Download Python 3.9+ for Windows
3. **Important**: Check "Add Python to PATH" during installation
4. Run the installer as Administrator
5. Open Command Prompt and verify: `python --version`

**Option 2: Using Microsoft Store**
1. Open Microsoft Store
2. Search for "Python 3.11" (or latest version)
3. Install the official Python package
4. Open Command Prompt and verify: `python --version`

**Option 3: Using Chocolatey**
```cmd
# Install Chocolatey first (run as Administrator)
# Then install Python
choco install python

# Verify installation
python --version
```

## 🚀 Quick Start

### 1. Download Project Files

**You should now have the project folder with these files:**
```
YOUR_REPO_NAME/
├── me_to_aws_calculator.py          # Core conversion logic
├── streamlit_app.py                 # Web interface
├── requirements.txt                 # Python dependencies
├── run_webapp.py                    # Launch script (Unix/macOS)
├── run_webapp.bat                   # Launch script (Windows)
├── README.md                        # This file
└── sample_files/                    # Sample files (if included)
    ├── template.xlsx                # Sample AWS template
    └── migration_data.xlsx          # Sample migration data
```

### 2. Set Up Virtual Environment (Recommended)

**macOS/Linux:**
```bash
# Navigate to project folder (adjust path as needed)
cd YOUR_REPO_NAME

# Create virtual environment
python3 -m venv converter-env

# Activate virtual environment
source converter-env/bin/activate

# You should see (converter-env) in your terminal prompt

# Install dependencies
pip install -r requirements.txt
```

**Windows (Command Prompt):**
```cmd
# Navigate to project folder (adjust path as needed)
cd YOUR_REPO_NAME

# Create virtual environment
python -m venv converter-env

# Activate virtual environment
converter-env\Scripts\activate

# You should see (converter-env) in your command prompt

# Install dependencies
pip install -r requirements.txt
```

**Windows (PowerShell):**
```powershell
# Navigate to project folder (adjust path as needed)
cd YOUR_REPO_NAME

# Create virtual environment
python -m venv converter-env

# Activate virtual environment
converter-env\Scripts\Activate.ps1

# If you get execution policy error, run:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Install dependencies
pip install -r requirements.txt
```

### 3. Alternative: Direct Installation (Not Recommended)

If you prefer not to use a virtual environment:

**macOS/Linux:**
```bash
pip3 install -r requirements.txt
```

**Windows:**
```cmd
pip install -r requirements.txt
```

### 4. Launch the Application

**Make sure your virtual environment is activated first!**
You should see `(converter-env)` in your terminal/command prompt.

**macOS/Linux:**
```bash
# Option A: Using the launcher script (Recommended)
python run_webapp.py

# Option B: Direct Streamlit command
streamlit run streamlit_app.py

# Option C: Using Python module
python -m streamlit run streamlit_app.py
```

**Windows:**
```cmd
# Option A: Using the batch file (Easiest)
run_webapp.bat

# Option B: Using the Python launcher
python run_webapp.py

# Option C: Direct Streamlit command
streamlit run streamlit_app.py
```

### 5. Access the Web Interface

The application will automatically open in your browser at:
**http://localhost:8501**

If it doesn't open automatically, manually navigate to that URL in your browser.

### 6. When You're Done

To deactivate the virtual environment:

**macOS/Linux:**
```bash
deactivate
```

**Windows:**
```cmd
deactivate
```

## 📖 How to Use

### Step 1: Prepare Your Files

You need two Excel files:

1. **Migration Evaluator Output**: Your exported migration data
2. **AWS Calculator Template**: Download from [AWS Calculator](https://calculator.aws/#/addService/ec2-instance)

### Step 2: Configure Settings

1. **Select Purchasing Option**: Choose from On-Demand, Reserved Instances, or Savings Plans
2. **Choose Migration Sheet**: Select the sheet containing your server data
3. **Set Output Filename**: Name your converted file

### Step 3: Upload and Convert

1. **Upload Migration File**: Drag and drop your Migration Evaluator Excel file
2. **Upload Template File**: Drag and drop your AWS Calculator template
3. **Click Convert**: Process your data
4. **Download Result**: Get your AWS Calculator-ready file

### Step 4: Import to AWS Calculator

1. Go to [AWS Calculator](https://calculator.aws/#/)
2. Navigate to EC2 service
3. Click "Bulk Import"
4. Upload your converted file
5. Review and adjust estimates as needed

## 📁 Project Structure

```
YOUR_REPO_NAME/
├── me_to_aws_calculator.py          # Core conversion logic
├── streamlit_app.py                 # Web interface
├── requirements.txt                 # Python dependencies
├── run_webapp.py                    # Launch script (Unix/macOS)
├── run_webapp.bat                   # Launch script (Windows)
├── README.md                        # This documentation
├── LICENSE                          # License file
├── .gitignore                       # Git ignore rules
└── sample_files/                    # Sample files (optional)
    ├── template.xlsx                # Sample AWS template
    └── migration_data.xlsx          # Sample migration data
```

## 🔧 Configuration Options

### Purchasing Options Available:
- **On-Demand**: Pay-as-you-go pricing
- **1-Year Plans**: No Upfront, Partial Upfront, All Upfront
- **3-Year Plans**: No Upfront, Partial Upfront, All Upfront
- **Compute Savings Plans**: 1-year and 3-year options
- **Standard Reserved Instances**: 1-year and 3-year options

### Supported Migration Evaluator Formats:
- Standard Migration Evaluator Excel exports
- Custom sheet names supported
- Multiple server entries per file
- Various operating systems (Windows, Linux, etc.)

## 🛠️ Troubleshooting

### Python Installation Issues

**macOS:**
```bash
# If python3 command not found
brew install python

# If pip not found
python3 -m ensurepip --upgrade

# Permission issues
sudo pip3 install -r requirements.txt
```

**Windows:**
```cmd
# If python command not found, add Python to PATH:
# 1. Search "Environment Variables" in Start Menu
# 2. Click "Environment Variables"
# 3. Under "System Variables", find "Path"
# 4. Add Python installation directory (usually C:\Python39\ or similar)

# If pip not found
python -m ensurepip --upgrade
```

### Virtual Environment Issues

**"venv module not found":**
```bash
# macOS/Linux
python3 -m pip install --user virtualenv
python3 -m virtualenv converter-env

# Windows
python -m pip install --user virtualenv
python -m virtualenv converter-env
```

**PowerShell Execution Policy Error (Windows):**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Common Application Issues

**"Module not found" errors:**
```bash
# Make sure virtual environment is activated
# You should see (converter-env) in your prompt

# Reinstall dependencies
pip install -r requirements.txt

# Force reinstall
pip install -r requirements.txt --force-reinstall
```

**Port 8501 already in use:**
```bash
# macOS/Linux
streamlit run streamlit_app.py --server.port 8502

# Windows
streamlit run streamlit_app.py --server.port 8502
```

**File upload issues:**
- Ensure files are valid Excel format (.xlsx)
- Check file size (recommended < 50MB)
- Verify Migration Evaluator export format

**Conversion errors:**
- Check that the migration sheet name is correct
- Ensure the AWS template is the official format
- Verify server data has required columns

### Browser Issues

**App doesn't open automatically:**
1. Manually go to http://localhost:8501
2. Try a different browser
3. Clear browser cache
4. Try incognito/private mode

**Interface looks broken:**
1. Refresh the page (F5 or Ctrl+R)
2. Try a different browser
3. Check browser console for errors (F12)

### Getting Help

1. **Check the logs**: Look for error messages in the terminal
2. **Verify file formats**: Ensure Excel files are not corrupted
3. **Test with samples**: Use provided sample files first
4. **Virtual environment**: Make sure it's activated
5. **Python version**: Ensure you're using Python 3.8+

## 📊 Data Mapping

The converter automatically maps:

| Migration Evaluator | AWS Calculator |
|-------------------|----------------|
| Server Name/ID | Description |
| Operating System | Operating System |
| CPU Cores | Instance Type |
| Memory (RAM) | Instance Type |
| Storage | EBS Volume |
| Environment | Workload Group |

### Instance Type Mapping Logic:
- **CPU + Memory** → Optimal EC2 instance type
- **Storage requirements** → EBS volume configuration
- **Operating System** → Correct OS selection
- **Environment tags** → Workload grouping

## 🔒 Privacy & Security

- **Local Processing**: All data stays on your machine
- **No Cloud Upload**: Files are not sent to external servers
- **Temporary Files**: Automatically cleaned up after conversion
- **No Data Storage**: No permanent storage of your data

## 📝 Requirements Details

### Python Dependencies:
```
pandas>=1.5.0          # Data processing
openpyxl>=3.0.0        # Excel file handling
xlrd>=2.0.0            # Excel file reading
streamlit>=1.28.0      # Web interface
```

### System Requirements:
- **CPU**: Any modern processor
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 100MB for application + space for your files
- **Network**: Not required (runs offline)

## 🚀 Advanced Usage

### Virtual Environment Management

**Reactivating your environment later:**

**macOS/Linux:**
```bash
cd YOUR_REPO_NAME
source converter-env/bin/activate
python run_webapp.py
```

**Windows:**
```cmd
cd YOUR_REPO_NAME
converter-env\Scripts\activate
python run_webapp.py
```

### Command Line Options:
```bash
# Custom port
streamlit run streamlit_app.py --server.port 8502

# Headless mode (no browser auto-open)
streamlit run streamlit_app.py --server.headless true

# Custom host (for network access)
streamlit run streamlit_app.py --server.address 0.0.0.0

# Combine options
streamlit run streamlit_app.py --server.port 8502 --server.headless true
```

### Network Access (Advanced)

To access from other devices on your network:

**macOS/Linux:**
```bash
# Find your IP address
ifconfig | grep "inet " | grep -v 127.0.0.1

# Start with network access
streamlit run streamlit_app.py --server.address 0.0.0.0 --server.port 8501
```

**Windows:**
```cmd
# Find your IP address
ipconfig

# Start with network access
streamlit run streamlit_app.py --server.address 0.0.0.0 --server.port 8501
```

Then access from other devices using: `http://YOUR_IP_ADDRESS:8501`

### Batch Processing:
For multiple files, you can use the core converter directly:
```python
from me_to_aws_calculator import METoAWSConverterFixed

converter = METoAWSConverterFixed(purchasing_option="On-Demand")
converter.load_migration_data("input.xlsx", "Sheet1")
converter.load_template_structure("template.xlsx")
converter.convert_and_fill_template("output.xlsx")
```

## 📄 License

This project is provided as-is for migration planning purposes. Please ensure compliance with your organization's data handling policies.

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Fork the repository** on GitHub
2. **Create a feature branch**: `git checkout -b feature/your-feature-name`
3. **Make your changes** and test thoroughly
4. **Commit your changes**: `git commit -am 'Add some feature'`
5. **Push to the branch**: `git push origin feature/your-feature-name`
6. **Create a Pull Request** on GitHub

### Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME

# Create development environment
python3 -m venv dev-env
source dev-env/bin/activate  # On Windows: dev-env\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests (if available)
python -m pytest

# Start development server
streamlit run streamlit_app.py
```

### Reporting Issues

Found a bug or have a feature request?

1. Check [existing issues](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/issues)
2. Create a [new issue](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/issues/new) with:
   - Clear description of the problem
   - Steps to reproduce
   - Expected vs actual behavior
   - Your operating system and Python version
   - Sample files (if applicable)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🌟 Support the Project

If this tool helps you with your AWS migration planning:

- ⭐ **Star the repository** on GitHub
- 🐛 **Report bugs** and suggest features
- 🤝 **Contribute** improvements
- 📢 **Share** with your colleagues

## 📞 Support & Community

- **Issues**: [GitHub Issues](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/issues)
- **Discussions**: [GitHub Discussions](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/discussions)
- **Wiki**: [Project Wiki](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/wiki)

For technical support:
1. Check this README for common solutions
2. Search [existing issues](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/issues)
3. Create a new issue with detailed information
4. Join the community discussions

---

## 🚀 Quick Links

- **[Download Latest Release](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/releases/latest)**
- **[View Source Code](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME)**
- **[Report Issues](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/issues)**
- **[Contribute](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME/blob/main/CONTRIBUTING.md)**

**Happy migrating! 🌟**

*Convert your migration data to AWS cost estimates in minutes, not hours.*

---

## 👨‍💻 Author & Contact

**[Mohamad Charaf]**  
*Sr. Solutions Architect | Cloud Migration Specialist*
- 📧 **Email**: [mcharaf@amazon.com](mailto:mcharaf@amazon.com)

---

**Made for the AWS migration community**