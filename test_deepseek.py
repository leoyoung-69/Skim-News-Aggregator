import os
from dotenv import load_dotenv

load_dotenv()

print("Testing DeepSeek setup...")
print("="*60)

# Test 1: Import
print("\n1. Testing openai import...")
try:
    import openai
    print("   ✓ openai library imported successfully")
except ImportError as e:
    print(f"   ✗ Import failed: {e}")
    print("   Fix: pip install openai")
    exit(1)

# Test 2: API Key
print("\n2. Checking API key...")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
if not DEEPSEEK_API_KEY:
    print("   ✗ No API key in .env")
    print("   Add to .env: DEEPSEEK_API_KEY=sk-your-key")
    exit(1)
print(f"   ✓ API key found (starts with: {DEEPSEEK_API_KEY[:7]}...)")

# Test 3: Create client
print("\n3. Creating DeepSeek client...")
try:
    client = openai.OpenAI(
        api_key=DEEPSEEK_API_KEY,
        base_url="https://api.deepseek.com"
    )
    print("   ✓ Client created successfully")
except Exception as e:
    print(f"   ✗ Client creation failed: {e}")
    exit(1)

# Test 4: Test API call
print("\n4. Testing API call...")
try:
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": "Say 'DeepSeek works!'"}],
        max_tokens=50
    )
    print(f"   ✓ Response: {response.choices[0].message.content}")
except Exception as e:
    print(f"   ✗ API call failed: {e}")
    print("\n   Possible issues:")
    print("   - Invalid API key")
    print("   - No credits")
    print("   - Network issue")
    exit(1)

print("\n" + "="*60)
print("✅ DeepSeek is working perfectly!")
print("="*60)