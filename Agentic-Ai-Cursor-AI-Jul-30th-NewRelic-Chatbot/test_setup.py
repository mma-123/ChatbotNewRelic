#!/usr/bin/env python3
"""
New Relic Chatbot Setup Test Script
This script helps verify that your setup is working correctly.
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_environment():
    """Test environment variable configuration"""
    print("🔧 Testing Environment Configuration...")
    
    required_vars = {
        'NEW_RELIC_API_KEY': 'New Relic API Key',
        'NEW_RELIC_ACCOUNT_ID': 'New Relic Account ID',
        'OPENAI_API_KEY': 'OpenAI API Key'
    }
    
    all_good = True
    for var, description in required_vars.items():
        value = os.getenv(var)
        if value:
            # Show first few characters for verification
            display_value = value[:8] + "..." if len(value) > 8 else value
            print(f"✅ {description}: {display_value}")
        else:
            print(f"❌ {description}: Not set")
            all_good = False
    
    return all_good

def test_newrelic_connection():
    """Test New Relic API connection"""
    print("\n🔗 Testing New Relic API Connection...")
    
    try:
        from newrelic_client import NewRelicClient
        
        client = NewRelicClient()
        
        # Test basic API call
        apps = client.get_apm_applications()
        
        if 'error' in apps:
            print(f"❌ API Connection Failed: {apps['error']}")
            return False
        else:
            print(f"✅ API Connection Successful")
            print(f"   Found {len(apps)} APM applications")
            return True
            
    except Exception as e:
        print(f"❌ API Connection Error: {str(e)}")
        return False

def test_openai_connection():
    """Test OpenAI API connection"""
    print("\n🤖 Testing OpenAI API Connection...")
    
    try:
        import openai
        from config import Config
        
        client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)
        
        # Test with a simple prompt
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": "Say 'Hello from New Relic Chatbot!'"}
            ],
            max_tokens=50
        )
        
        print("✅ OpenAI API Connection Successful")
        print(f"   Response: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ OpenAI API Connection Error: {str(e)}")
        return False

def test_chatbot():
    """Test chatbot functionality"""
    print("\n💬 Testing Chatbot Functionality...")
    
    try:
        from chatbot_engine import NewRelicChatbot
        
        chatbot = NewRelicChatbot()
        
        # Test with a simple question
        test_question = "What is logging bytes in New Relic?"
        response = chatbot.process_question(test_question)
        
        if response.get('response'):
            print("✅ Chatbot is working correctly")
            print(f"   Test question: {test_question}")
            print(f"   Response type: {response.get('type', 'unknown')}")
            return True
        else:
            print("❌ Chatbot returned empty response")
            return False
            
    except Exception as e:
        print(f"❌ Chatbot Error: {str(e)}")
        return False

def test_streamlit():
    """Test if Streamlit can be imported"""
    print("\n📊 Testing Streamlit...")
    
    try:
        import streamlit
        print("✅ Streamlit is available")
        return True
    except ImportError:
        print("❌ Streamlit not found. Install with: pip install streamlit")
        return False

def main():
    """Run all tests"""
    print("🧪 New Relic Chatbot Setup Test")
    print("=" * 40)
    
    tests = [
        ("Environment Variables", test_environment),
        ("New Relic API", test_newrelic_connection),
        ("OpenAI API", test_openai_connection),
        ("Chatbot Engine", test_chatbot),
        ("Streamlit", test_streamlit)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {str(e)}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 40)
    print("📋 Test Summary:")
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nResults: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your setup is ready to go.")
        print("   Run 'python run.py' or 'streamlit run app.py' to start the chatbot.")
    else:
        print("\n⚠️  Some tests failed. Please check the errors above and fix them.")
        print("   Refer to the README.md for setup instructions.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 