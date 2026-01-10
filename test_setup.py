#!/usr/bin/env python3
"""
Setup Verification Script
Run this first to make sure everything is installed correctly!
"""

import sys

print("="*60)
print("NEWSLETTER AGGREGATOR - SETUP VERIFICATION")
print("="*60)
print()

# Check Python version
print("1. Checking Python version...")
version = sys.version_info
if version.major == 3 and version.minor >= 7:
    print(f"   ✓ Python {version.major}.{version.minor}.{version.micro} (Good!)")
else:
    print(f"   ✗ Python {version.major}.{version.minor} (Need 3.7+)")
    print("   Please upgrade Python: https://www.python.org/downloads/")

print()

# Check required packages
print("2. Checking required packages...")

packages = {
    'beautifulsoup4': 'bs4',
    'google-genai': 'google.genai',
    'anthropic': 'anthropic',
    'openai': 'openai'
}

installed = []
missing = []

for package_name, import_name in packages.items():
    try:
        __import__(import_name)
        print(f"   ✓ {package_name} installed")
        installed.append(package_name)
    except ImportError:
        print(f"   ✗ {package_name} NOT installed")
        missing.append(package_name)

print()

# Check for at least one AI library
print("3. Checking AI provider libraries...")
ai_libs = ['google.genai', 'anthropic', 'openai']
has_ai = any(lib in [packages[p] for p in installed] for lib in ai_libs)

if has_ai:
    print("   ✓ At least one AI provider is installed")
else:
    print("   ✗ No AI provider installed")
    print("   You need at least one of: google-genai, anthropic, or openai")

print()

# Summary
print("="*60)
print("SUMMARY")
print("="*60)

if not missing or (missing and 'beautifulsoup4' not in missing and has_ai):
    print()
    print("✓ Setup looks good! You're ready to configure and run the script.")
    print()
    print("Next steps:")
    print("1. Get your Gmail App Password")
    print("2. Get your AI API key (Gemini recommended)")
    print("3. Edit newsletter_aggregator_multi_ai.py with your credentials")
    print("4. Run: python newsletter_aggregator_multi_ai.py")
else:
    print()
    print("✗ Some packages are missing. Install them with:")
    print()
    if 'beautifulsoup4' in missing:
        print("   REQUIRED:")
        print("   pip install beautifulsoup4")
        print()
    
    ai_missing = [p for p in missing if p in ['google-genai', 'anthropic', 'openai']]
    if ai_missing and not has_ai:
        print("   AI PROVIDER (choose at least one):")
        print("   pip install google-genai           # Gemini (FREE!)")
        
        # Check if they have the old library
        try:
            import google.generativeai
            print("     (Note: You have 'google-generativeai' installed, but this script needs 'google-genai')")
        except ImportError:
            pass
            
        print("   pip install anthropic               # Claude")
        print("   pip install openai                  # ChatGPT")
        print()
    
    print("   Or install everything:")
    print("   pip install beautifulsoup4 google-genai anthropic openai")

print()
print("="*60)

# Test Gmail connection (if configured)
print()
print("4. Testing configuration...")
print("   (This will check if your config file has the right format)")
print()

try:
    # Try to read the main script
    with open('newsletter_aggregator_multi_ai.py', 'r') as f:
        content = f.read()
        
        # Check if it's been configured
        if 'your-email@gmail.com' in content:
            print("   ⚠ Gmail not configured yet")
            print("   Edit newsletter_aggregator_multi_ai.py and add your email")
        else:
            print("   ✓ Gmail appears to be configured")
        
        if 'GOOGLE_API_KEY = ""' in content and 'ANTHROPIC_API_KEY = ""' in content and 'OPENAI_API_KEY = ""' in content:
            print("   ⚠ No AI API key configured yet")
            print("   Edit newsletter_aggregator_multi_ai.py and add at least one API key")
        else:
            print("   ✓ At least one AI API key appears to be configured")
            
except FileNotFoundError:
    print("   ⚠ newsletter_aggregator_multi_ai.py not found in current directory")
    print("   Make sure you're running this from the project folder")

print()
print("="*60)
print("Run this script anytime to check your setup!")
print("="*60)
