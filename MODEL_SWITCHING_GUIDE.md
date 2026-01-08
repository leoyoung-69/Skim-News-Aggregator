# How to Switch Between AI Models - Complete Guide

## 🎯 Quick Answer

Just change ONE line in your script:

```python
AI_PROVIDER = "gemini"   # Change this to: "gemini", "claude", or "openai"
```

That's it! But let's explore all your options...

---

## 📋 Method 1: Simple Switch (Easiest)

### Step 1: Make sure the library is installed

```bash
# For Gemini
pip install google-generativeai

# For Claude
pip install anthropic

# For ChatGPT
pip install openai
```

### Step 2: Get the API key

- **Gemini**: https://aistudio.google.com/apikey
- **Claude**: https://console.anthropic.com/settings/keys
- **ChatGPT**: https://platform.openai.com/api-keys

### Step 3: Edit the config

Open `newsletter_aggregator_multi_ai.py` and find this section:

```python
# AI Provider Keys (only fill in the one(s) you want to use)
OPENAI_API_KEY = ""              # Optional: sk-...
ANTHROPIC_API_KEY = ""           # Optional: sk-ant-...
GOOGLE_API_KEY = "AIzaSyC..."   # Your Gemini key

# Choose your preferred AI provider
AI_PROVIDER = "gemini"  # ← CHANGE THIS LINE
```

### Examples:

**Switch to Gemini (FREE):**
```python
GOOGLE_API_KEY = "AIzaSyC..."
AI_PROVIDER = "gemini"
```

**Switch to Claude:**
```python
ANTHROPIC_API_KEY = "sk-ant-..."
AI_PROVIDER = "claude"
```

**Switch to ChatGPT:**
```python
OPENAI_API_KEY = "sk-..."
AI_PROVIDER = "openai"
```

### Step 4: Run the script

```bash
python newsletter_aggregator_multi_ai.py
```

Done! It will now use your chosen AI model.

---

## 🔄 Method 2: Switch on the Fly (Advanced)

Want to use different models for different tasks? Modify the script:

### A) Different AI for Different Categories

```python
def smart_summarize(content, category):
    """Use different AI based on category"""
    
    if category == 'tech':
        # Claude is best at tech content
        return summarize_content(content, "claude")
    
    elif category == 'business':
        # ChatGPT is good for business
        return summarize_content(content, "openai")
    
    else:
        # Gemini for everything else (it's free!)
        return summarize_content(content, "gemini")
```

Then in `fetch_newsletters()`, replace:
```python
summary = summarize_content(content)
```

With:
```python
summary = smart_summarize(content, category)
```

### B) Time-Based Switching

```python
def time_based_summarize(content):
    """Use free tier during day, paid at night"""
    from datetime import datetime
    
    hour = datetime.now().hour
    
    if 9 <= hour <= 17:  # 9 AM to 5 PM
        # Use free Gemini during work hours
        return summarize_content(content, "gemini")
    else:
        # Use premium Claude at other times
        return summarize_content(content, "claude")
```

### C) Cost-Based Switching

```python
def cost_optimized_summarize(content):
    """Use Gemini first, fallback to others if rate limited"""
    
    try:
        # Try free Gemini first
        return summarize_content(content, "gemini")
    except Exception as e:
        print(f"  Gemini failed, trying Claude...")
        try:
            return summarize_content(content, "claude")
        except:
            print(f"  Claude failed, trying OpenAI...")
            return summarize_content(content, "openai")
```

---

## 🎨 Method 3: Create Model Profiles

Create different configurations for different use cases:

```python
# At the top of your script, add model profiles

MODEL_PROFILES = {
    'budget': {
        'provider': 'gemini',
        'description': 'Free tier, good quality'
    },
    'premium': {
        'provider': 'claude',
        'description': 'Best quality, costs money'
    },
    'balanced': {
        'provider': 'openai',
        'description': 'Good balance of cost and quality'
    }
}

# Choose your profile
ACTIVE_PROFILE = 'budget'  # Change to: 'budget', 'premium', or 'balanced'
AI_PROVIDER = MODEL_PROFILES[ACTIVE_PROFILE]['provider']
```

Now just change `ACTIVE_PROFILE` instead of remembering provider names!

---

## 🧪 Method 4: A/B Testing (Compare Models)

Want to test which AI gives better summaries? Here's how:

### Create a comparison script:

```python
def compare_models(content):
    """Generate summaries from all available models"""
    
    results = {}
    
    if GOOGLE_API_KEY:
        print("
Getting Gemini summary...")
        results['gemini'] = summarize_content(content, 'gemini')
    
    if ANTHROPIC_API_KEY:
        print("Getting Claude summary...")
        results['claude'] = summarize_content(content, 'claude')
    
    if OPENAI_API_KEY:
        print("Getting ChatGPT summary...")
        results['openai'] = summarize_content(content, 'openai')
    
    return results

# Use it:
def fetch_newsletters_with_comparison():
    """Process ONE newsletter with all models for comparison"""
    
    mail = connect_gmail()
    if not mail:
        return
    
    mail.select('inbox')
    status, messages = mail.search(None, 'UNSEEN')
    
    if not messages[0]:
        print("No new messages")
        return
    
    # Get just the first email
    email_id = messages[0].split()[0]
    
    # ... extract content (same as before) ...
    
    # Compare all models
    print("
" + "="*60)
    print("COMPARING AI MODELS")
    print("="*60)
    
    summaries = compare_models(content)
    
    for model, summary in summaries.items():
        print(f"
{model.upper()}:")
        print("-" * 40)
        print(summary)
        print()
    
    print("="*60)
    print("Which one do you prefer? Update AI_PROVIDER accordingly!")
```

Add this at the bottom of your script:
```python
if __name__ == "__main__":
    # Uncomment to compare models:
    # fetch_newsletters_with_comparison()
    
    # Normal operation:
    fetch_newsletters()
```

---

## 📊 Method 5: Dynamic Model Selection Based on Content

Automatically choose the best model for each newsletter:

```python
def auto_select_model(content, subject):
    """Intelligently choose AI model based on content"""
    
    content_lower = (subject + " " + content).lower()
    word_count = len(content.split())
    
    # For very long content, use most cost-effective
    if word_count > 3000:
        return "gemini"  # Free for long content
    
    # For technical content, use Claude (best at technical)
    tech_keywords = ['code', 'programming', 'api', 'technical', 'algorithm']
    if any(keyword in content_lower for keyword in tech_keywords):
        return "claude"
    
    # For short news, use ChatGPT (fast and concise)
    if word_count < 500:
        return "openai"
    
    # Default to free option
    return "gemini"

# Then in fetch_newsletters():
model = auto_select_model(content, subject)
summary = summarize_content(content, model)
print(f"  Using {model.upper()} for this newsletter")
```

---

## 🎛️ Method 6: Command Line Arguments

Let you choose the model when running the script:

Add this at the top of your script:

```python
import sys

# Check for command line argument
if len(sys.argv) > 1:
    model_arg = sys.argv[1].lower()
    if model_arg in ['gemini', 'claude', 'openai']:
        AI_PROVIDER = model_arg
        print(f"Using {AI_PROVIDER} (from command line)")
    else:
        print(f"Unknown model: {model_arg}")
        print("Valid options: gemini, claude, openai")
        sys.exit(1)
```

Now run with:
```bash
# Use Gemini
python newsletter_aggregator_multi_ai.py gemini

# Use Claude
python newsletter_aggregator_multi_ai.py claude

# Use ChatGPT
python newsletter_aggregator_multi_ai.py openai

# No argument = uses default from config
python newsletter_aggregator_multi_ai.py
```

---

## 🔍 Model Comparison Cheat Sheet

| Feature | Gemini | Claude | ChatGPT |
|---------|--------|--------|---------|
| **Cost** | FREE! | ~$0.25/1M | ~$0.15/1M |
| **Quality** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **Speed** | ⚡⚡⚡ | ⚡⚡⚡ | ⚡⚡ |
| **Best For** | Budget users | Premium quality | Balance |
| **Tech Content** | Good | Excellent | Good |
| **Business Content** | Good | Great | Great |
| **Long Content** | Excellent | Great | Good |
| **Setup Difficulty** | Easy | Easy | Medium |
| **Free Tier** | ✅ Generous | ❌ None | ❌ None |

---

## 💡 Recommendations

### For Beginners:
```python
AI_PROVIDER = "gemini"  # Free, simple, good quality
```

### For Quality Seekers:
```python
AI_PROVIDER = "claude"  # Best summaries, worth the cost
```

### For Budget Optimization:
```python
# Use this hybrid approach:
def smart_summarize(content, category):
    if category in ['tech', 'important']:
        return summarize_content(content, "claude")  # Pay for important
    else:
        return summarize_content(content, "gemini")  # Free for the rest
```

### For Testing:
```python
# Add all three API keys and compare:
compare_models(sample_content)
# Then choose your favorite
```

---

## 🔧 Switching Checklist

When switching models, make sure:

- [ ] Library is installed (`pip install [library-name]`)
- [ ] API key is added to config
- [ ] API key is valid (test it first)
- [ ] You have credits (for Claude/ChatGPT)
- [ ] Rate limits are understood
- [ ] AI_PROVIDER is updated in config

---

## 📝 Example: Complete Switching Workflow

Let's say you want to switch from Gemini to Claude:

**Step 1: Install Claude library**
```bash
pip install anthropic
```

**Step 2: Get API key**
- Go to: https://console.anthropic.com/settings/keys
- Create new key
- Copy it (starts with "sk-ant-")

**Step 3: Add credits**
- Go to: https://console.anthropic.com/settings/billing
- Add $10 (lasts a long time)

**Step 4: Update config**
```python
ANTHROPIC_API_KEY = "sk-ant-api03-..."  # Your key
AI_PROVIDER = "claude"  # Change from "gemini"
```

**Step 5: Test it**
```bash
python test_setup.py  # Verify it's installed
python newsletter_aggregator_multi_ai.py  # Run it
```

**Step 6: Monitor usage**
- Check: https://console.anthropic.com/settings/usage
- Watch your spending

---

## ⚠️ Common Mistakes to Avoid

1. **Forgetting to install the library**
   ```bash
   # Error: ModuleNotFoundError: No module named 'anthropic'
   # Fix: pip install anthropic
   ```

2. **Wrong API key format**
   ```python
   # Wrong: GOOGLE_API_KEY = "sk-ant-..."  # That's a Claude key!
   # Right: GOOGLE_API_KEY = "AIza..."     # Gemini starts with AIza
   ```

3. **Not updating AI_PROVIDER**
   ```python
   # Wrong: Added Claude key but AI_PROVIDER still = "gemini"
   # Right: ANTHROPIC_API_KEY = "..." AND AI_PROVIDER = "claude"
   ```

4. **Running out of credits**
   - Set usage limits in your AI provider dashboard
   - Monitor spending regularly

---

## 🎓 Advanced: Create a Model Switcher Function

For maximum flexibility:

```python
class ModelSwitcher:
    def __init__(self):
        self.models = {
            'gemini': {
                'available': bool(GOOGLE_API_KEY),
                'cost': 0,
                'quality': 4,
                'speed': 5
            },
            'claude': {
                'available': bool(ANTHROPIC_API_KEY),
                'cost': 3,
                'quality': 5,
                'speed': 5
            },
            'openai': {
                'available': bool(OPENAI_API_KEY),
                'cost': 2,
                'quality': 4,
                'speed': 3
            }
        }
    
    def get_best_model(self, priority='cost'):
        """Choose model based on priority"""
        available = {k: v for k, v in self.models.items() if v['available']}
        
        if not available:
            raise Exception("No AI models configured!")
        
        if priority == 'cost':
            return min(available, key=lambda k: available[k]['cost'])
        elif priority == 'quality':
            return max(available, key=lambda k: available[k]['quality'])
        elif priority == 'speed':
            return max(available, key=lambda k: available[k]['speed'])
        else:
            return list(available.keys())[0]
    
    def get_available_models(self):
        """List all configured models"""
        return [k for k, v in self.models.items() if v['available']]

# Usage:
switcher = ModelSwitcher()
print(f"Available models: {switcher.get_available_models()}")
best_for_cost = switcher.get_best_model('cost')
best_for_quality = switcher.get_best_model('quality')

print(f"Best for cost: {best_for_cost}")
print(f"Best for quality: {best_for_quality}")
```

---

## 🎯 Quick Commands Reference

```bash
# Install all models
pip install google-generativeai anthropic openai

# Install specific model
pip install google-generativeai  # Gemini only
pip install anthropic            # Claude only
pip install openai               # ChatGPT only

# Run with specific model (if you add command line support)
python newsletter_aggregator_multi_ai.py gemini
python newsletter_aggregator_multi_ai.py claude
python newsletter_aggregator_multi_ai.py openai

# Test which models are available
python test_setup.py
```

---

## 🚀 My Personal Recommendation

Start with this setup:

```python
# Primary: Use free Gemini for most content
AI_PROVIDER = "gemini"

# Future: When you need better quality, switch to:
AI_PROVIDER = "claude"

# Test both with the compare function, then decide!
```

**Why?** 
- Gemini is free and works great
- You can always upgrade to Claude later
- No need to commit money upfront

---

**Remember: You can switch anytime! There's no lock-in.** 🔄
