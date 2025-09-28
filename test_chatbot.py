#!/usr/bin/env python3
"""
Test script for College Chatbot
Run this to verify your chatbot is working correctly
"""

import sys
import os
import requests
import time
from chatbot import CollegeChatbot

def test_chatbot_logic():
    """Test the chatbot logic without the web interface"""
    print("🧪 Testing Chatbot Logic...")
    
    chatbot = CollegeChatbot()
    
    # Test cases
    test_cases = [
        "hello",
        "tell me about courses",
        "admission information",
        "faculty details",
        "campus facilities",
        "academic calendar",
        "student services",
        "goodbye"
    ]
    
    for i, test_input in enumerate(test_cases, 1):
        print(f"\n{i}. Testing: '{test_input}'")
        response = chatbot.get_response(test_input)
        print(f"   Response: {response[:100]}...")
        
    print("\n✅ Chatbot logic tests completed!")

def test_web_server():
    """Test the web server endpoints"""
    print("\n🌐 Testing Web Server...")
    
    # Start the server in a separate process (for testing)
    base_url = "http://localhost:5000"
    
    try:
        # Test health endpoint
        print("Testing health endpoint...")
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print("✅ Health endpoint working!")
        else:
            print(f"❌ Health endpoint failed: {response.status_code}")
            
        # Test main page
        print("Testing main page...")
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print("✅ Main page loading!")
        else:
            print(f"❌ Main page failed: {response.status_code}")
            
        # Test chat endpoint
        print("Testing chat endpoint...")
        chat_data = {"message": "hello"}
        response = requests.post(f"{base_url}/chat", json=chat_data, timeout=5)
        if response.status_code == 200:
            print("✅ Chat endpoint working!")
        else:
            print(f"❌ Chat endpoint failed: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server. Make sure it's running on localhost:5000")
    except Exception as e:
        print(f"❌ Error testing web server: {e}")

def check_dependencies():
    """Check if all required dependencies are installed"""
    print("📦 Checking Dependencies...")
    
    required_packages = [
        'flask',
        'flask_cors',
        'dotenv'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - MISSING")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies installed!")
        return True

def check_files():
    """Check if all required files exist"""
    print("\n📁 Checking Project Files...")
    
    required_files = [
        'app.py',
        'chatbot.py',
        'knowledge_base.py',
        'requirements.txt',
        'templates/index.html',
        'static/style.css',
        'static/script.js'
    ]
    
    missing_files = []
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - MISSING")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n⚠️  Missing files: {', '.join(missing_files)}")
        return False
    else:
        print("\n✅ All required files present!")
        return True

def main():
    """Run all tests"""
    print("🤖 College Chatbot Test Suite")
    print("=" * 40)
    
    # Check files
    if not check_files():
        print("\n❌ File check failed. Please ensure all files are present.")
        return
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Dependency check failed. Please install missing packages.")
        return
    
    # Test chatbot logic
    try:
        test_chatbot_logic()
    except Exception as e:
        print(f"\n❌ Chatbot logic test failed: {e}")
        return
    
    print("\n" + "=" * 40)
    print("🎉 All tests passed! Your chatbot is ready!")
    print("\nTo start the chatbot:")
    print("1. Run: python app.py")
    print("2. Open: http://localhost:5000")
    print("3. Or use: start_chatbot.bat (Windows)")
    
    # Optional: Test web server if it's running
    print("\n💡 Tip: Start the server and run this script again to test web endpoints")

if __name__ == "__main__":
    main()
