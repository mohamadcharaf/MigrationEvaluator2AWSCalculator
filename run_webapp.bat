@echo off
echo 🚀 Starting Migration Evaluator to AWS Calculator Web App...
echo ============================================================

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python first.
    pause
    exit /b 1
)

REM Install dependencies if needed
echo 📦 Installing dependencies...
python -m pip install -r requirements.txt

REM Launch the web app
echo.
echo 🌐 Launching web application...
echo 📱 The app will open in your default browser
echo 🔗 If it doesn't open automatically, go to: http://localhost:8501
echo.
echo ⏹️  Press Ctrl+C to stop the server
echo ============================================================

python -m streamlit run streamlit_app.py --server.headless false --server.port 8501 --browser.gatherUsageStats false

echo.
echo 👋 Web app stopped. Thank you for using the converter!
pause