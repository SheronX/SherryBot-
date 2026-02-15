#!/usr/bin/env python3
"""
Test script to verify the Discord bot setup
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    
    try:
        import discord
        print("✅ discord.py installed")
    except ImportError:
        print("❌ discord.py not installed")
        return False
    
    try:
        import fastapi
        print("✅ FastAPI installed")
    except ImportError:
        print("❌ FastAPI not installed")
        return False
    
    try:
        import uvicorn
        print("✅ Uvicorn installed")
    except ImportError:
        print("❌ Uvicorn not installed")
        return False
    
    try:
        import aiohttp
        print("✅ aiohttp installed")
    except ImportError:
        print("❌ aiohttp not installed")
        return False
    
    try:
        from dotenv import load_dotenv
        print("✅ python-dotenv installed")
    except ImportError:
        print("❌ python-dotenv not installed")
        return False
    
    try:
        import jinja2
        print("✅ Jinja2 installed")
    except ImportError:
        print("❌ Jinja2 not installed")
        return False
    
    return True


def test_files():
    """Test if all required files exist"""
    print("\nTesting file structure...")
    
    required_files = [
        "bot.py",
        "web_service.py",
        "main.py",
        "requirements.txt",
        ".env.example",
        ".gitignore",
        "README.md",
        "web/templates/dashboard.html"
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} not found")
            all_exist = False
    
    return all_exist


def test_env_file():
    """Test if .env file exists"""
    print("\nTesting configuration...")
    
    if os.path.exists(".env"):
        print("✅ .env file exists")
        
        from dotenv import load_dotenv
        load_dotenv()
        
        token = os.getenv("DISCORD_BOT_TOKEN")
        if token and token != "your_discord_bot_token_here":
            print("✅ DISCORD_BOT_TOKEN is set")
            return True
        else:
            print("⚠️  DISCORD_BOT_TOKEN not set or using default value")
            print("   Please update .env file with your bot token")
            return False
    else:
        print("⚠️  .env file not found")
        print("   Please copy .env.example to .env and add your bot token")
        return False


def main():
    """Main test function"""
    print("=" * 60)
    print("Discord Bot Setup Test")
    print("=" * 60)
    
    results = []
    
    # Test imports
    results.append(("Imports", test_imports()))
    
    # Test files
    results.append(("File Structure", test_files()))
    
    # Test env file
    results.append(("Configuration", test_env_file()))
    
    # Print summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(result for _, result in results)
    
    if all_passed:
        print("\n🎉 All tests passed! Your bot is ready to run.")
        print("\nNext steps:")
        print("1. Make sure you have a .env file with your DISCORD_BOT_TOKEN")
        print("2. Run: python main.py")
        print("3. Open http://localhost:8000 in your browser")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
