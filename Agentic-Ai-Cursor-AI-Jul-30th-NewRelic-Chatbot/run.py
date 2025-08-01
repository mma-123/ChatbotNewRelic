#!/usr/bin/env python3
"""
New Relic Chatbot Runner Script
This script provides an alternative way to start the Streamlit application
with additional setup checks and helpful information.
"""

import os
import sys
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if all required dependencies are installed"""
    required_packages = [
        'streamlit',
        'requests',
        'python-dotenv',
        'openai',
        'pandas',
        'plotly'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Install missing packages with:")
        print("   pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies are installed")
    return True

def check_environment():
    """Check if environment variables are set up"""
    required_vars = [
        'NEW_RELIC_API_KEY',
        'NEW_RELIC_ACCOUNT_ID',
        'OPENAI_API_KEY'
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print("⚠️  Missing environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\n📝 Please create a .env file with your API keys")
        print("   See env_example.txt for the required format")
        return False
    
    print("✅ Environment variables are configured")
    return True

def check_files():
    """Check if all required files exist"""
    required_files = [
        'app.py',
        'config.py',
        'chatbot_engine.py',
        'newrelic_client.py',
        'requirements.txt'
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    if missing_files:
        print("❌ Missing required files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    
    print("✅ All required files are present")
    return True

def main():
    """Main runner function"""
    print("🤖 New Relic Chatbot Assistant")
    print("=" * 40)
    
    # Check setup
    print("\n🔍 Checking setup...")
    
    if not check_files():
        print("\n❌ Setup check failed. Please ensure all files are present.")
        sys.exit(1)
    
    if not check_dependencies():
        print("\n❌ Dependencies check failed. Please install missing packages.")
        sys.exit(1)
    
    if not check_environment():
        print("\n⚠️  Environment check failed. The app may not work properly.")
        print("   You can still try to run the app, but some features may not work.")
        response = input("\nContinue anyway? (y/N): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    print("\n✅ Setup check completed successfully!")
    
    # Start the application
    print("\n🚀 Starting New Relic Chatbot...")
    print("   The application will open in your browser at http://localhost:8501")
    print("   Press Ctrl+C to stop the application")
    print("\n" + "=" * 40)
    
    try:
        # Run streamlit app
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Failed to start application: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print("\n❌ Streamlit not found. Please install it with:")
        print("   pip install streamlit")
        sys.exit(1)

if __name__ == "__main__":
    main() 