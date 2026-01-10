#!/usr/bin/env python3
"""
Newsletter Aggregator - Fetch and summarize emails using AI
Supports: OpenAI, Claude, Gemini, DeepSeek
"""

import imaplib
import email
from email.header import decode_header
import sqlite3
from datetime import datetime, timedelta
import os
from bs4 import BeautifulSoup
import time
from dotenv import load_dotenv

load_dotenv()

# ============================================================================
# CONFIGURATION
# ============================================================================

GMAIL_USER = os.getenv("GMAIL_USER", "")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY", "")
AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini")

# Email filters
FILTER_DAYS_BACK = 7
FILTER_STATUS = "ALL"  # "UNSEEN", "ALL", or "SEEN"
MAX_EMAILS = 10
EXCLUDE_SENDERS = ["@x.com", "@twitter.com"]

# ============================================================================
# DATABASE
# ============================================================================

def init_database():
    conn = sqlite3.connect('newsletters.db')
    conn.execute('''CREATE TABLE IF NOT EXISTS newsletters
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  subject TEXT, sender TEXT, received_date TEXT,
                  content TEXT, category TEXT, summary TEXT,
                  ai_provider TEXT, processed INTEGER DEFAULT 0)''')
    conn.commit()
    conn.close()

# ============================================================================
# GMAIL
# ============================================================================

def connect_gmail():
    if not GMAIL_USER or not GMAIL_APP_PASSWORD:
        print("[ERROR] Set GMAIL_USER and GMAIL_APP_PASSWORD in .env")
        return None
    try:
        mail = imaplib.IMAP4_SSL('imap.gmail.com')
        mail.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        print("[OK] Connected to Gmail")
        return mail
    except Exception as e:
        print(f"[ERROR] Gmail connection failed: {e}")
        return None

def clean_html(html):
    soup = BeautifulSoup(html, 'html.parser')
    for tag in soup(["script", "style", "meta", "link"]):
        tag.decompose()
    return ' '.join(soup.get_text().split())

def categorize(text):
    text = text.lower()
    if any(w in text for w in ['tech', 'ai', 'software', 'programming']):
        return 'tech'
    if any(w in text for w in ['business', 'market', 'finance', 'investment']):
        return 'business'
    if any(w in text for w in ['news', 'politics', 'government']):
        return 'news'
    return 'general'

# ============================================================================
# AI SUMMARIZATION
# ============================================================================

def summarize(content):
    prompt = f"Summarize in 2-3 sentences:\n\n{content[:3000]}"

    if AI_PROVIDER == "deepseek":
        try:
            import openai
            client = openai.OpenAI(api_key=DEEPSEEK_API_KEY, base_url="https://api.deepseek.com")
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"  DeepSeek error: {e}")

    elif AI_PROVIDER == "gemini":
        try:
            from google import genai
            client = genai.Client(api_key=GOOGLE_API_KEY)
            response = client.models.generate_content(model="gemini-2.0-flash", contents=prompt)
            return response.text
        except Exception as e:
            print(f"  Gemini error: {e}")

    elif AI_PROVIDER == "claude":
        try:
            import anthropic
            client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
            message = client.messages.create(
                model="claude-3-5-haiku-20241022",
                max_tokens=150,
                messages=[{"role": "user", "content": prompt}]
            )
            return message.content[0].text
        except Exception as e:
            print(f"  Claude error: {e}")

    elif AI_PROVIDER == "openai":
        try:
            import openai
            client = openai.OpenAI(api_key=OPENAI_API_KEY)
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=150
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"  OpenAI error: {e}")

    return "Summary unavailable"

# ============================================================================
# MAIN
# ============================================================================

def fetch_newsletters():
    mail = connect_gmail()
    if not mail:
        return

    mail.select('INBOX')

    # Build search
    since_date = (datetime.now() - timedelta(days=FILTER_DAYS_BACK)).strftime("%d-%b-%Y")
    search = f'SINCE {since_date}' if FILTER_DAYS_BACK > 0 else 'ALL'
    if FILTER_STATUS != "ALL":
        search = f'{FILTER_STATUS} {search}'

    print(f"Searching: {search}")
    status, messages = mail.search(None, search)

    if status != 'OK' or not messages[0]:
        print("No emails found")
        return

    email_ids = messages[0].split()
    print(f"Found {len(email_ids)} emails")

    conn = sqlite3.connect('newsletters.db')
    c = conn.cursor()
    processed = 0

    for email_id in email_ids[:MAX_EMAILS]:
        try:
            status, msg_data = mail.fetch(email_id, '(RFC822)')
            if status != 'OK':
                continue

            message = email.message_from_bytes(msg_data[0][1])

            # Get subject
            subject = decode_header(message['Subject'])[0][0]
            if isinstance(subject, bytes):
                subject = subject.decode('utf-8', errors='replace')
            subject = subject or "No Subject"

            sender = message.get('From', '')
            date = message.get('Date', '')

            # Skip excluded senders
            if any(ex in sender.lower() for ex in EXCLUDE_SENDERS):
                print(f"Skipping: {subject[:40]}...")
                continue

            print(f"\nProcessing: {subject[:40]}...")

            # Extract content
            content = ""
            if message.is_multipart():
                for part in message.walk():
                    if part.get_content_type() == 'text/html':
                        content = clean_html(part.get_payload(decode=True).decode('utf-8', errors='ignore'))
                        break
                    elif part.get_content_type() == 'text/plain' and not content:
                        content = part.get_payload(decode=True).decode('utf-8', errors='ignore')
            else:
                payload = message.get_payload(decode=True)
                if payload:
                    content = payload.decode('utf-8', errors='ignore')

            category = categorize(subject + " " + content[:500])
            print(f"  Category: {category}")

            print(f"  Using {AI_PROVIDER.upper()}...")
            summary = summarize(content)
            print(f"  Summary: {summary[:80]}...")

            c.execute('''INSERT INTO newsletters
                        (subject, sender, received_date, content, category, summary, ai_provider, processed)
                        VALUES (?, ?, ?, ?, ?, ?, ?, 1)''',
                     (subject, sender, date, content[:5000], category, summary, AI_PROVIDER))
            conn.commit()
            processed += 1
            time.sleep(1)

        except Exception as e:
            print(f"  Error: {e}")
            continue

    conn.close()
    mail.close()
    mail.logout()
    print(f"\n[DONE] Processed: {processed}")

def show_digest():
    conn = sqlite3.connect('newsletters.db')
    c = conn.cursor()
    c.execute('SELECT subject, sender, summary, category, ai_provider FROM newsletters ORDER BY id DESC LIMIT 20')
    results = c.fetchall()
    conn.close()

    if not results:
        print("No newsletters found")
        return

    print("\n" + "=" * 60)
    print("NEWSLETTER DIGEST")
    print("=" * 60)

    for subject, sender, summary, category, provider in results:
        # Safe print for Windows
        subject = (subject or "").encode('ascii', 'replace').decode()
        sender = (sender or "").encode('ascii', 'replace').decode()
        summary = (summary or "").encode('ascii', 'replace').decode()

        print(f"\n[{category.upper()}] {subject[:50]}")
        print(f"  From: {sender[:40]}")
        print(f"  {summary[:100]}")

    print("\n" + "=" * 60)

if __name__ == "__main__":
    print(f"Newsletter Aggregator | AI: {AI_PROVIDER.upper()}")
    print("=" * 60)

    init_database()
    fetch_newsletters()
    show_digest()
