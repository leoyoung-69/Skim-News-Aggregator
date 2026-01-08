# Complete Beginner Setup Guide - Start to Finish

This guide assumes you're starting from scratch. Follow step by step!

---

## 📋 What You'll Need (Checklist)

- [ ] A computer (Windows, Mac, or Linux)
- [ ] Internet connection
- [ ] Gmail account (or create a new one)
- [ ] 30 minutes of time
- [ ] No prior coding experience needed!

---

## Step 1: Install Python (The Programming Language)

### For Windows:

1. **Download Python:**
   - Go to: https://www.python.org/downloads/
   - Click the big yellow "Download Python 3.12.x" button
   - The file will be named something like `python-3.12.1-amd64.exe`

2. **Install Python:**
   - Double-click the downloaded file
   - ⚠️ **IMPORTANT**: Check the box "Add Python to PATH" at the bottom!
   - Click "Install Now"
   - Wait for installation to complete (2-3 minutes)
   - Click "Close"

3. **Verify Installation:**
   - Press `Windows Key + R`
   - Type `cmd` and press Enter (opens Command Prompt)
   - Type: `python --version`
   - You should see: `Python 3.12.x`

### For Mac:

1. **Download Python:**
   - Go to: https://www.python.org/downloads/
   - Click "Download Python 3.12.x"
   - File: `python-3.12.1-macos11.pkg`

2. **Install Python:**
   - Double-click the downloaded file
   - Follow the installer (click "Continue" and "Install")
   - Enter your Mac password when asked
   - Click "Close"

3. **Verify Installation:**
   - Press `Command + Space`
   - Type `terminal` and press Enter
   - Type: `python3 --version`
   - You should see: `Python 3.12.x`

### For Linux (Ubuntu/Debian):

```bash
# Python is usually pre-installed, but let's update it
sudo apt update
sudo apt install python3 python3-pip
python3 --version
```

---

## Step 2: Install a Code Editor (Where You'll Edit Files)

You have several options. Pick one:

### Option A: VS Code (Recommended for Beginners)

**Why VS Code?**
- Free and powerful
- Easy to use
- Great Python support
- Most popular choice

**Installation:**

1. **Download:**
   - Go to: https://code.visualstudio.com/
   - Click "Download for Windows/Mac/Linux"

2. **Install:**
   - Run the installer
   - Accept defaults and click "Next" → "Install"
   - Click "Finish"

3. **Setup for Python:**
   - Open VS Code
   - Click Extensions icon (left sidebar, looks like 4 squares)
   - Search for "Python"
   - Click "Install" on the official Microsoft Python extension
   - Wait for installation (1 minute)

### Option B: PyCharm Community (Good for Python Focus)

1. Go to: https://www.jetbrains.com/pycharm/download/
2. Download "Community" version (free)
3. Install and open

### Option C: Sublime Text / Notepad++ (Lightweight)

- Sublime: https://www.sublimetext.com/
- Notepad++: https://notepad-plus-plus.org/ (Windows only)

**For this guide, I'll assume you're using VS Code.**

---

## Step 3: Download the Project Files

### Method 1: Download from Files (Easiest)

1. **Create a project folder:**
   - Windows: Create folder `C:\Users\YourName\newsletter-aggregator`
   - Mac: Create folder `/Users/YourName/newsletter-aggregator`
   - Linux: Create folder `~/newsletter-aggregator`

2. **Download the files:**
   - Save these files I provided to your project folder:
     - `newsletter_aggregator_multi_ai.py`
     - `requirements_multi_ai.txt`
     - `AI_SETUP_GUIDE.md`

3. **Open in VS Code:**
   - Open VS Code
   - Click "File" → "Open Folder"
   - Select your `newsletter-aggregator` folder
   - Click "Select Folder"

### Method 2: Copy-Paste (Alternative)

1. Create a new folder for your project
2. Open VS Code
3. Open your folder in VS Code
4. Create new files and copy the code I provided

---

## Step 4: Set Up Python Virtual Environment (Keeps Things Organized)

A virtual environment is like a separate container for your project's dependencies. It's optional but recommended.

### In VS Code:

1. **Open Terminal in VS Code:**
   - Click "Terminal" → "New Terminal" (or press Ctrl+` )
   - You'll see a terminal at the bottom

2. **Create Virtual Environment:**

   **Windows (in VS Code terminal):**
   ```cmd
   python -m venv venv
   venv\Scripts\activate
   ```

   **Mac/Linux (in VS Code terminal):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **You'll see (venv) before your prompt:**
   ```
   (venv) C:\Users\YourName\newsletter-aggregator>
   ```
   This means the virtual environment is active!

---

## Step 5: Install Dependencies (The Libraries You Need)

With your virtual environment activated:

### For Full Installation (All AI Providers):

```bash
pip install beautifulsoup4 google-generativeai anthropic openai
```

### For Minimal Installation (Just Gemini - Recommended):

```bash
pip install beautifulsoup4 google-generativeai
```

**This will take 1-2 minutes.** You'll see text scrolling as packages install.

When done, you'll see:
```
Successfully installed beautifulsoup4-4.12.2 google-generativeai-0.8.3
```

---

## Step 6: Get Your Gmail App Password

1. **Go to Google Account:**
   - Visit: https://myaccount.google.com/

2. **Enable 2-Step Verification:**
   - Click "Security" (left sidebar)
   - Scroll to "2-Step Verification"
   - Click "Get started" and follow instructions
   - (If already enabled, skip this)

3. **Create App Password:**
   - Stay in "Security" section
   - Scroll down to "App passwords"
   - Click it (you may need to re-enter your password)
   - Select "Mail" and your device name
   - Click "Generate"
   - **Copy the 16-character password** (looks like: abcd efgh ijkl mnop)
   - Save it somewhere safe!

---

## Step 7: Get Your AI API Key (Using Gemini - It's Free!)

1. **Go to Google AI Studio:**
   - Visit: https://aistudio.google.com/apikey
   - Sign in with your Google account

2. **Create API Key:**
   - Click "Get API Key"
   - Click "Create API key in new project"
   - **Copy your API key** (starts with "AIza...")
   - Save it somewhere safe!

---

## Step 8: Configure the Script

1. **Open the Python file in VS Code:**
   - Click on `newsletter_aggregator_multi_ai.py` in the left sidebar

2. **Find the configuration section** (near the top):
   ```python
   # ============================================================================
   # CONFIGURATION - Choose your AI provider(s)
   # ============================================================================
   
   GMAIL_USER = "your-email@gmail.com"
   GMAIL_APP_PASSWORD = "your-app-password"
   
   # AI Provider Keys (only fill in the one(s) you want to use)
   OPENAI_API_KEY = ""  # Optional: sk-...
   ANTHROPIC_API_KEY = ""  # Optional: sk-ant-...
   GOOGLE_API_KEY = ""  # Optional: Get from Google AI Studio
   
   # Choose your preferred AI provider: "openai", "claude", or "gemini"
   AI_PROVIDER = "claude"  # Change this to switch providers
   ```

3. **Update with your information:**
   ```python
   GMAIL_USER = "myemail@gmail.com"  # Your actual email
   GMAIL_APP_PASSWORD = "abcd efgh ijkl mnop"  # The 16-char password from Step 6
   
   GOOGLE_API_KEY = "AIzaSyC..."  # Your API key from Step 7
   
   AI_PROVIDER = "gemini"  # We're using Gemini (free!)
   ```

4. **Save the file:**
   - Press `Ctrl+S` (Windows/Linux) or `Cmd+S` (Mac)
   - Or click "File" → "Save"

---

## Step 9: Subscribe to Some Newsletters

Before running the script, subscribe to some newsletters using your Gmail account:

**Good newsletters to start with:**
- Morning Brew: https://www.morningbrew.com/
- TLDR Newsletter: https://tldr.tech/
- The Hustle: https://thehustle.co/
- Substack newsletters in your interests

Just sign up with your Gmail address and wait for emails to arrive (or check if you already have some unread newsletters).

---

## Step 10: Run the Script! 🚀

1. **Make sure your virtual environment is active:**
   - You should see `(venv)` in your terminal
   - If not, run the activate command from Step 4 again

2. **Run the script:**

   **Windows:**
   ```cmd
   python newsletter_aggregator_multi_ai.py
   ```

   **Mac/Linux:**
   ```bash
   python3 newsletter_aggregator_multi_ai.py
   ```

3. **What you'll see:**
   ```
   Newsletter Aggregator - Multi-AI Support
   ============================================================
   Current AI Provider: GEMINI
   ============================================================

   1. Fetching newsletters from Gmail...
   ✓ Connected to Gmail
   Found 5 unread emails

   Processing: Morning Brew - Tech Edition...
     Category: tech
     Using GEMINI for summarization...
     Summary: This newsletter covers recent developments in AI...

   ✓ Processing complete!

   2. Generating digest...
   ============================================================
   NEWSLETTER DIGEST
   ============================================================

   ── TECH ──

   📰 Morning Brew - Tech Edition
      From: team@morningbrew.com
      This newsletter covers recent developments in AI...
      [via gemini]
   ```

4. **Check your database:**
   - You'll see a new file: `newsletters.db`
   - This contains all your processed newsletters!

---

## Common Issues & Solutions

### "python is not recognized"
- **Problem:** Python not in PATH
- **Solution:** 
  - Reinstall Python and CHECK "Add Python to PATH"
  - Or use full path: `C:\Python312\python.exe` (Windows)

### "No module named 'beautifulsoup4'"
- **Problem:** Dependencies not installed
- **Solution:** 
  ```bash
  pip install beautifulsoup4 google-generativeai
  ```

### "Authentication failed" (Gmail)
- **Problem:** Wrong password or not using App Password
- **Solution:** 
  - Make sure you're using the 16-character App Password
  - NOT your regular Gmail password
  - Re-generate App Password if needed

### "Invalid API key" (Gemini)
- **Problem:** Wrong API key format
- **Solution:** 
  - Key should start with "AIza"
  - Copy the full key from Google AI Studio
  - No extra spaces

### "venv\Scripts\activate" doesn't work (Windows)
- **Problem:** Execution policy restriction
- **Solution:**
  ```cmd
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```
  Then try activating again

---

## Project Structure

After setup, your folder should look like this:

```
newsletter-aggregator/
│
├── venv/                          # Virtual environment (created by you)
│   ├── Scripts/ or bin/
│   └── Lib/ or lib/
│
├── newsletter_aggregator_multi_ai.py  # Main script
├── requirements_multi_ai.txt          # Dependencies list
├── AI_SETUP_GUIDE.md                 # AI setup instructions
│
└── newsletters.db                    # Database (created when you run script)
```

---

## What Each Tool Does

| Tool | Purpose | Required? |
|------|---------|-----------|
| **Python** | Programming language to run the script | ✅ Yes |
| **pip** | Installs Python packages/libraries | ✅ Yes (comes with Python) |
| **VS Code** | Text editor to write/edit code | ✅ Recommended |
| **beautifulsoup4** | Parses HTML from emails | ✅ Yes |
| **google-generativeai** | Connects to Gemini API | ✅ Yes (for Gemini) |
| **anthropic** | Connects to Claude API | ⚪ Optional (for Claude) |
| **openai** | Connects to ChatGPT API | ⚪ Optional (for ChatGPT) |
| **Virtual environment** | Isolates project dependencies | ⚪ Optional but recommended |

---

## Testing Your Setup

Create a simple test file to make sure Python works:

1. **Create new file** in VS Code: `test.py`

2. **Add this code:**
   ```python
   print("Python is working!")
   
   try:
       import bs4
       print("✓ BeautifulSoup installed")
   except:
       print("✗ BeautifulSoup not installed")
   
   try:
       import google.generativeai
       print("✓ Google AI installed")
   except:
       print("✗ Google AI not installed")
   
   print("\nAll set! Ready to run the newsletter aggregator!")
   ```

3. **Run it:**
   ```bash
   python test.py
   ```

4. **Expected output:**
   ```
   Python is working!
   ✓ BeautifulSoup installed
   ✓ Google AI installed
   
   All set! Ready to run the newsletter aggregator!
   ```

---

## Next Steps After Setup

1. **Let newsletters accumulate** for a day or two
2. **Run the script** daily or when you have unread newsletters
3. **Check the digest** to see summaries
4. **Adjust categories** to match your interests
5. **Try different AI providers** to compare quality

---

## Quick Reference Commands

### Activate Virtual Environment:
```bash
# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### Install Dependencies:
```bash
pip install beautifulsoup4 google-generativeai
```

### Run Script:
```bash
# Windows
python newsletter_aggregator_multi_ai.py

# Mac/Linux
python3 newsletter_aggregator_multi_ai.py
```

### Deactivate Virtual Environment:
```bash
deactivate
```

---

## Video Tutorials (If You Get Stuck)

If you prefer video instructions:

- **Installing Python:** Search YouTube for "How to install Python on [your OS]"
- **Installing VS Code:** Search "VS Code setup for Python"
- **Using Terminal/Command Prompt:** Search "Terminal basics for beginners"

---

## Get Help

If you run into issues:

1. **Read the error message** - it usually tells you what's wrong
2. **Google the error** - add "Python" to your search
3. **Check your config** - make sure API keys are correct
4. **Try the test script** above to isolate the issue

---

## You're Ready! 🎉

Follow these steps in order, and you'll have a working newsletter aggregator in about 30 minutes!

The hardest part is the initial setup - once it's running, it's smooth sailing!
