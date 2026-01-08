# Multi-AI Setup Guide: Claude, Gemini & ChatGPT

## 🎯 Quick Comparison

| Provider | Cost (per 1M tokens) | Free Tier | Speed | Quality | Best For |
|----------|---------------------|-----------|-------|---------|----------|
| **Gemini** | $0.075 | ✅ 15 req/min | ⚡⚡⚡ | ⭐⭐⭐⭐ | **Budget users** |
| **Claude** | $0.25 | ❌ Pay-as-go | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | **Best quality** |
| **ChatGPT** | $0.15 | ❌ Pay-as-go | ⚡⚡ | ⭐⭐⭐⭐ | Balanced |

**Recommendation:** Start with **Gemini** (it's free!), then try Claude if you want premium quality.

---

## Installation

### Step 1: Install Python Libraries

**Install all three (to have options):**
```bash
pip install beautifulsoup4 openai anthropic google-generativeai
```

**Or install only what you need:**

For Gemini only (recommended for beginners):
```bash
pip install beautifulsoup4 google-generativeai
```

For Claude only:
```bash
pip install beautifulsoup4 anthropic
```

For ChatGPT only:
```bash
pip install beautifulsoup4 openai
```

---

## Getting API Keys

### Option 1: Google Gemini (FREE - RECOMMENDED!)

**Why Gemini?**
- ✅ FREE up to 15 requests/minute (360/hour, 8,640/day!)
- ✅ No credit card required for free tier
- ✅ Excellent quality
- ✅ Very fast

**Setup Steps:**

1. **Go to Google AI Studio**
   - Visit: https://aistudio.google.com/apikey
   - Sign in with your Google account

2. **Create API Key**
   - Click "Get API Key"
   - Click "Create API key in new project"
   - Copy your API key (starts with "AIza...")

3. **Add to Script**
   ```python
   GOOGLE_API_KEY = "AIzaSyC..."  # Your key here
   AI_PROVIDER = "gemini"
   ```

**Free Tier Limits:**
- 15 requests per minute
- 1,500 requests per day
- 1 million requests per month
- **No credit card needed!**

**Cost after free tier:**
- Input: $0.075 per 1M tokens
- Output: $0.30 per 1M tokens
- Still cheapest option!

---

### Option 2: Anthropic Claude (PREMIUM QUALITY)

**Why Claude?**
- ✅ Best quality summaries
- ✅ Very fast (Haiku model)
- ✅ Great at understanding context
- 💰 Slightly more expensive

**Setup Steps:**

1. **Sign up for Anthropic Console**
   - Visit: https://console.anthropic.com/
   - Create account
   - Add payment method (required, no free tier)

2. **Get API Key**
   - Go to: https://console.anthropic.com/settings/keys
   - Click "Create Key"
   - Copy your API key (starts with "sk-ant-...")

3. **Add Credits**
   - Go to: https://console.anthropic.com/settings/billing
   - Add $10-20 to start (lasts a long time)
   - Set usage limits to control spending

4. **Add to Script**
   ```python
   ANTHROPIC_API_KEY = "sk-ant-..."  # Your key here
   AI_PROVIDER = "claude"
   ```

**Cost:**
- Claude 3.5 Haiku: $0.25 per 1M input tokens
- Each summary: ~$0.01-0.05
- 100 newsletters/month: ~$5-10
- 500 newsletters/month: ~$20-25

---

### Option 3: OpenAI ChatGPT (BALANCED)

**Why ChatGPT?**
- ✅ Well-known and reliable
- ✅ Good quality
- 💰 Mid-range pricing

**Setup Steps:**

1. **Sign up for OpenAI**
   - Visit: https://platform.openai.com/signup
   - Create account
   - Verify email and phone

2. **Add Payment Method**
   - Go to: https://platform.openai.com/settings/organization/billing/overview
   - Add credit card
   - Add $10-20 credits to start

3. **Create API Key**
   - Go to: https://platform.openai.com/api-keys
   - Click "Create new secret key"
   - Copy your API key (starts with "sk-...")

4. **Set Usage Limits** (Important!)
   - Go to: https://platform.openai.com/settings/organization/limits
   - Set monthly limit (e.g., $20/month)
   - This prevents unexpected charges

5. **Add to Script**
   ```python
   OPENAI_API_KEY = "sk-..."  # Your key here
   AI_PROVIDER = "openai"
   ```

**Cost:**
- GPT-4o-mini: $0.15 per 1M input tokens
- Each summary: ~$0.01-0.05
- 100 newsletters/month: ~$5-8
- 500 newsletters/month: ~$15-20

---

## Complete Configuration

Edit `newsletter_aggregator_multi_ai.py`:

```python
# Gmail Settings (same as before)
GMAIL_USER = "your-aggregator@gmail.com"
GMAIL_APP_PASSWORD = "abcd efgh ijkl mnop"  # 16-char app password

# AI API Keys (fill in the one(s) you have)
OPENAI_API_KEY = ""  # Optional
ANTHROPIC_API_KEY = ""  # Optional
GOOGLE_API_KEY = "AIzaSyC..."  # Recommended!

# Choose which AI to use
AI_PROVIDER = "gemini"  # Options: "gemini", "claude", or "openai"
```

---

## Usage Examples

### Use Gemini (Free!)
```python
GOOGLE_API_KEY = "AIzaSyC..."
AI_PROVIDER = "gemini"
```

### Use Claude (Best Quality)
```python
ANTHROPIC_API_KEY = "sk-ant-..."
AI_PROVIDER = "claude"
```

### Use ChatGPT
```python
OPENAI_API_KEY = "sk-..."
AI_PROVIDER = "openai"
```

### Compare All Three
Add all three API keys, then run:
```python
# In the script, uncomment at the bottom:
sample = "Your newsletter content..."
compare_ai_providers(sample)
```

This will show you summaries from all three AIs so you can choose your favorite!

---

## Running the Script

```bash
python newsletter_aggregator_multi_ai.py
```

The script will:
1. Connect to Gmail
2. Fetch unread newsletters
3. Summarize using your chosen AI
4. Store in database
5. Generate digest

---

## Cost Comparison (500 newsletters/month)

| Provider | Monthly Cost | Notes |
|----------|-------------|-------|
| **Gemini** | **$0** | Free tier covers it! |
| ChatGPT | ~$15-20 | Good balance |
| Claude | ~$20-25 | Premium quality |

**For most users: Start with Gemini (free), switch to Claude if you want better quality.**

---

## Switching Between Providers

You can switch anytime by changing one line:

```python
AI_PROVIDER = "gemini"  # Change to "claude" or "openai"
```

The database tracks which AI created each summary, so you can mix and match!

---

## Troubleshooting

### Gemini Errors

**"API key not valid"**
- Make sure you copied the full key from Google AI Studio
- Key should start with "AIza"

**"Rate limit exceeded"**
- Free tier: 15 requests/minute
- Add delays: `time.sleep(5)` between requests
- Or upgrade to paid tier for higher limits

### Claude Errors

**"Invalid API key"**
- Key should start with "sk-ant-"
- Make sure you copied it correctly from Anthropic Console

**"Insufficient credits"**
- Add more credits in Anthropic Console billing section
- Check usage: https://console.anthropic.com/settings/billing

### ChatGPT Errors

**"You exceeded your current quota"**
- Add credits: https://platform.openai.com/settings/organization/billing/overview
- Check usage: https://platform.openai.com/usage

**"Rate limit reached"**
- Free tier has strict limits
- Upgrade to paid tier or add delays

---

## Advanced: Mix Multiple AIs

You can use different AIs for different categories:

```python
def smart_summarize(content, category):
    if category == 'tech':
        return summarize_content(content, "claude")  # Best for tech
    elif category == 'business':
        return summarize_content(content, "openai")  # Good for business
    else:
        return summarize_content(content, "gemini")  # Free for others
```

---

## My Recommendation

**For Beginners:**
1. Start with **Gemini** (completely free!)
2. No credit card needed
3. 360 free summaries per hour is plenty

**For Quality Seekers:**
1. Try **Claude** for a week ($5)
2. Compare quality with Gemini
3. Decide if the quality difference is worth the cost

**For Production/High Volume:**
1. Use **Gemini** for most content (free)
2. Use **Claude** only for important newsletters
3. Best cost/quality balance

---

## Quick Start (Copy-Paste Ready)

**For Gemini (FREE):**
```bash
pip install beautifulsoup4 google-generativeai
# Get key from: https://aistudio.google.com/apikey
# Set in script: GOOGLE_API_KEY = "AIza..." and AI_PROVIDER = "gemini"
python newsletter_aggregator_multi_ai.py
```

**For Claude (PREMIUM):**
```bash
pip install beautifulsoup4 anthropic
# Get key from: https://console.anthropic.com/settings/keys
# Set in script: ANTHROPIC_API_KEY = "sk-ant-..." and AI_PROVIDER = "claude"
python newsletter_aggregator_multi_ai.py
```

Done! 🚀
