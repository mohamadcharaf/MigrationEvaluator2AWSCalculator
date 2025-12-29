#!/usr/bin/env python3
"""
Launcher script for the Migration Evaluator to AWS Calculator web app.
"""

import subprocess
import sys
import os

def main():
    """Launch the Streamlit web application."""
    
    print("🚀 Starting Migration Evaluator to AWS Calculator Web App...")
    print("=" * 60)
    
    # Check if streamlit is installed
    try:
        import streamlit
        print("✅ Streamlit is installed")
    except ImportError:
        print("❌ Streamlit not found. Installing dependencies...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed")
    
    # Launch Streamlit app
    try:
        print("\n🌐 Launching web application...")
        print("📱 The app will open in your default browser")
        print("🔗 If it doesn't open automatically, go to: http://localhost:8501")
        print("\n⏹️  Press Ctrl+C to stop the server")
        print("=" * 60)
        
        # Run streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.headless", "false",
            "--server.port", "8501",
            "--browser.gatherUsageStats", "false"
        ])
        
    except KeyboardInterrupt:
        print("\n\n👋 Web app stopped. Thank you for using the converter!")
    except Exception as e:
        print(f"\n❌ Error starting web app: {e}")
        print("💡 Try running manually: streamlit run streamlit_app.py")

if __name__ == "__main__":
    main()