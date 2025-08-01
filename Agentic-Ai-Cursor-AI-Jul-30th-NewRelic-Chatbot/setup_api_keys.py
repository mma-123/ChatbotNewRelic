#!/usr/bin/env python3
"""
API Key Setup Script for New Relic Chatbot
This script helps you configure your API keys for the chatbot.
"""

import os
import getpass
from pathlib import Path

def setup_api_keys():
    """Interactive setup for API keys"""
    print("🔧 New Relic Chatbot API Key Setup")
    print("=" * 50)
    
    # Check if .env file exists
    env_file = Path(".env")
    
    # Get current values
    current_openai_key = os.getenv('OPENAI_API_KEY', '')
    current_nr_key = os.getenv('NEW_RELIC_API_KEY', '')
    current_nr_account = os.getenv('NEW_RELIC_ACCOUNT_ID', '')
    
    print("\n📋 Current Configuration:")
    print(f"OpenAI API Key: {'✅ Set' if current_openai_key and current_openai_key != 'your_openai_api_key_here' else '❌ Not set'}")
    print(f"New Relic API Key: {'✅ Set' if current_nr_key and current_nr_key != 'NRAK-3JUBXSLK2VHNVHQPWNKRI0NB6WI' else '❌ Not set'}")
    print(f"New Relic Account ID: {'✅ Set' if current_nr_account and current_nr_account != 'your_account_id_here' else '❌ Not set'}")
    
    print("\n🔑 Setting up API Keys:")
    print("(Press Enter to skip if you don't want to change a key)")
    
    # OpenAI API Key
    print("\n1️⃣ OpenAI API Key:")
    print("   Get your key from: https://platform.openai.com/api-keys")
    openai_key = input("   Enter your OpenAI API key: ").strip()
    
    # New Relic Account ID
    print("\n2️⃣ New Relic Account ID:")
    print("   Find this in your New Relic account settings")
    nr_account = input("   Enter your New Relic Account ID: ").strip()
    
    # Create or update .env file
    env_content = []
    
    # Add OpenAI key if provided
    if openai_key:
        env_content.append(f"OPENAI_API_KEY={openai_key}")
    elif current_openai_key and current_openai_key != 'your_openai_api_key_here':
        env_content.append(f"OPENAI_API_KEY={current_openai_key}")
    else:
        env_content.append("OPENAI_API_KEY=your_openai_api_key_here")
    
    # Add New Relic key
    env_content.append("NEW_RELIC_API_KEY=NRAK-3JUBXSLK2VHNVHQPWNKRI0NB6WI")
    
    # Add New Relic Account ID if provided
    if nr_account:
        env_content.append(f"NEW_RELIC_ACCOUNT_ID={nr_account}")
    elif current_nr_account and current_nr_account != 'your_account_id_here':
        env_content.append(f"NEW_RELIC_ACCOUNT_ID={current_nr_account}")
    else:
        env_content.append("NEW_RELIC_ACCOUNT_ID=your_account_id_here")
    
    # Add region
    env_content.append("NEW_RELIC_REGION=US")
    
    # Write to .env file
    try:
        with open('.env', 'w') as f:
            f.write('\n'.join(env_content))
        print("\n✅ Configuration saved to .env file!")
        
        # Show summary
        print("\n📊 Setup Summary:")
        if openai_key:
            print("✅ OpenAI API Key: Updated")
        if nr_account:
            print("✅ New Relic Account ID: Updated")
        print("✅ New Relic API Key: Already configured")
        
        print("\n🚀 You can now restart the application for full AI capabilities!")
        print("   Run: streamlit run app.py")
        
    except Exception as e:
        print(f"\n❌ Error saving configuration: {e}")
        print("Please create a .env file manually with the following content:")
        print("\n".join(env_content))

if __name__ == "__main__":
    setup_api_keys() 