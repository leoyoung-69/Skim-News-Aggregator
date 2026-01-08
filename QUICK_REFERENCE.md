# Quick Reference Cheat Sheet

## 🚀 First Time Setup (Do Once)

```bash
# 1. Install Python dependencies
pip install beautifulsoup4 google-generativeai

# 2. Test your setup
python test_setup.py

# 3. Configure the script
# Edit newsletter_aggregator_multi_ai.py:
#   - Add your Gmail address
#   - Add your Gmail App Password
#   - Add your Gemini API key
#   - Set AI_PROVIDER = "gemini"

# 4. Run it!
python newsletter_aggregator_multi_ai.py
```

---

## 📝 Daily Commands

```bash
# Activate virtual environment (if using one)
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

# Run the aggregator
python newsletter_aggregator_multi_ai.py

# Deactivate when done
deactivate
```

---

## 🔧 Configuration Quick Edit

Open `newsletter_aggregator_multi_ai.py` and find this section:

```python
GMAIL_USER = "your-email@gmail.com"          # Your Gmail
GMAIL_APP_PASSWORD = "abcd efgh ijkl mnop"   # 16-char App Password
GOOGLE_API_KEY = "AIzaSyC..."               # Gemini API key
AI_PROVIDER = "gemini"                       # Don't change (it's free!)
```

---

## 🌐 Important Links

| What | URL |
|------|-----|
| Gmail App Password | https://myaccount.google.com/apppasswords |
| Gemini API Key | https://aistudio.google.com/apikey |
| Claude API Key | https://console.anthropic.com/settings/keys |
| OpenAI API Key | https://platform.openai.com/api-keys |
| Python Download | https://www.python.org/downloads/ |
| VS Code Download | https://code.visualstudio.com/ |

---

## 🐛 Troubleshooting Commands

```bash
# Check Python is installed
python --version

# Check pip is working
pip --version

# List installed packages
pip list

# Reinstall a package
pip uninstall beautifulsoup4
pip install beautifulsoup4

# Update a package
pip install --upgrade google-generativeai

# Clear pip cache (if install fails)
pip cache purge
```

---

## 📊 Database Queries

```bash
# Open database
sqlite3 newsletters.db

# Then run SQL commands:
```

```sql
-- See all newsletters
SELECT subject, category FROM newsletters;

-- Count by category
SELECT category, COUNT(*) as count 
FROM newsletters 
GROUP BY category;

-- Latest 5 newsletters
SELECT subject, summary 
FROM newsletters 
ORDER BY id DESC 
LIMIT 5;

-- Search for tech newsletters
SELECT subject, summary 
FROM newsletters 
WHERE category = 'tech';

-- Exit
.quit
```

---

## 💡 Common Customizations

### Change processing limit (default: 10)
```python
# In fetch_newsletters() function, find:
for email_id in email_ids[:10]:  # Change 10 to whatever you want

# Process only 5 at a time:
for email_id in email_ids[:5]:

# Process all:
for email_id in email_ids:
```

### Add custom categories
```python
# In categorize_content() function, add to dictionary:
categories = {
    'tech': ['technology', 'ai', 'software'],
    'finance': ['stocks', 'crypto', 'trading'],  # Add your own!
    'startup': ['founder', 'venture', 'vc'],      # Add your own!
}
```

### Filter specific senders only
```python
# In fetch_newsletters(), change search:
status, messages = mail.search(None, 'UNSEEN FROM "newsletter@substack.com"')

# Multiple senders:
status, messages = mail.search(None, 'UNSEEN (FROM "newsletter@substack.com" OR FROM "news@medium.com")')
```

---

## 🔄 Switching AI Providers

Just change one line in the config:

```python
# Use Gemini (FREE)
AI_PROVIDER = "gemini"

# Use Claude (BEST QUALITY)
AI_PROVIDER = "claude"

# Use ChatGPT
AI_PROVIDER = "openai"
```

Remember to install the corresponding library:
```bash
pip install google-generativeai  # For Gemini
pip install anthropic            # For Claude
pip install openai               # For ChatGPT
```

---

## 📅 Automation Setup

### Windows Task Scheduler
1. Open Task Scheduler
2. Create Basic Task
3. Name: "Newsletter Aggregator"
4. Trigger: Daily at 8:00 AM
5. Action: Start a program
   - Program: `C:\Python312\python.exe`
   - Arguments: `C:\path\to\newsletter_aggregator_multi_ai.py`

### Mac/Linux Cron Job
```bash
# Edit crontab
crontab -e

# Add this line (runs daily at 8 AM)
0 8 * * * cd /path/to/project && /usr/bin/python3 newsletter_aggregator_multi_ai.py

# Save and exit
```

---

## 💰 Cost Tracking

### Gemini (FREE tier limits):
- 15 requests per minute
- 1,500 requests per day
- 1 million requests per month
- **Cost: $0**

### Paid tiers (per 100 summaries):
- Gemini: ~$0.50
- ChatGPT: ~$5-8
- Claude: ~$5-10

---

## 🎯 Project File Structure

```
newsletter-aggregator/
│
├── newsletter_aggregator_multi_ai.py    # Main script ⭐
├── test_setup.py                        # Setup checker
├── requirements_multi_ai.txt            # Dependencies list
├── AI_SETUP_GUIDE.md                    # Detailed AI setup
├── COMPLETE_SETUP_GUIDE.md              # Full setup guide
├── QUICK_REFERENCE.md                   # This file!
│
├── venv/                                # Virtual environment
│   └── ...
│
└── newsletters.db                       # Your data (auto-created)
```

---

## ⚡ Pro Tips

1. **Start small:** Process 5 newsletters first, then scale up
2. **Use Gemini:** It's free and excellent quality
3. **Check digest daily:** Run script once per day
4. **Archive old newsletters:** Delete from Gmail to save space
5. **Backup database:** Copy `newsletters.db` occasionally
6. **Set rate limits:** Add `time.sleep(2)` between requests
7. **Label in Gmail:** Auto-label newsletters for easy management

---

## 🆘 Getting Help

**Error messages:**
- Copy the full error
- Google: "Python [your error message]"
- Check the COMPLETE_SETUP_GUIDE.md troubleshooting section

**Setup issues:**
- Run `python test_setup.py` to diagnose
- Check Python version: `python --version` (need 3.7+)
- Verify packages: `pip list`

---

## 🎓 Learning More

Want to customize further? Learn these topics:

- **Python basics:** Variables, functions, loops
- **SQLite:** Database queries
- **Gmail API:** Advanced email handling
- **Regular expressions:** Better text parsing
- **Web scraping:** BeautifulSoup advanced usage

Resources:
- Python.org tutorials: https://docs.python.org/3/tutorial/
- SQLite tutorial: https://www.sqlitetutorial.net/
- BeautifulSoup docs: https://www.crummy.com/software/BeautifulSoup/

---

**Keep this file handy! Bookmark it for quick reference.** 📌
