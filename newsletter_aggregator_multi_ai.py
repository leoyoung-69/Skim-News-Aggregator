#!/usr/bin/env python3
"""
Multi-AI Newsletter Aggregator
Supports: OpenAI (ChatGPT), Anthropic (Claude), Google (Gemini)
Choose the best API for your needs!
"""

import imaplib
import email
from email.header import decode_header
import sqlite3
from datetime import datetime
import re
from bs4 import BeautifulSoup
import time

# ============================================================================
# CONFIGURATION - Choose your AI provider(s)
# ============================================================================

GMAIL_USER = "your-email@gmail.com"
GMAIL_APP_PASSWORD = "your-app-password"

# AI Provider Keys (only fill in the one(s) you want to use)
OPENAI_API_KEY = ""  # Optional: sk-...
ANTHROPIC_API_KEY = ""  # Optional: sk-ant-...
GOOGLE_API_KEY = ""  # Optional: Get from Google AI Studio
DEEPSEEK_API_KEY = ""  # Optional: sk-... (Get from platform.deepseek.com)

# Choose your preferred AI provider: "openai", "claude", "gemini", or "deepseek"
AI_PROVIDER = "gemini"  # Change this to switch providers

# ============================================================================
# Database setup
# ============================================================================

def init_database():
    """Create SQLite database for storing newsletters"""
    conn = sqlite3.connect('newsletters.db')
    c = conn.cursor()
    
    c.execute('''CREATE TABLE IF NOT EXISTS newsletters
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  subject TEXT,
                  sender TEXT,
                  received_date TEXT,
                  content TEXT,
                  category TEXT,
                  summary TEXT,
                  ai_provider TEXT,
                  processed INTEGER DEFAULT 0)''')
    
    conn.commit()
    conn.close()

def connect_gmail():
    """Connect to Gmail via IMAP"""
    try:
        mail = imaplib.IMAP4_SSL('imap.gmail.com')
        mail.login(GMAIL_USER, GMAIL_APP_PASSWORD)
        print("✓ Connected to Gmail")
        return mail
    except Exception as e:
        print(f"✗ Failed to connect: {e}")
        return None

def clean_html(html_content):
    """Extract clean text from HTML email"""
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Remove scripts, styles, and other non-content
    for script in soup(["script", "style", "meta", "link"]):
        script.decompose()
    
    # Get text
    text = soup.get_text()
    
    # Clean up whitespace
    lines = (line.strip() for line in text.splitlines())
    chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
    text = ' '.join(chunk for chunk in chunks if chunk)
    
    return text

def categorize_content(subject, content):
    """Simple keyword-based categorization (free, no API needed)"""
    text = (subject + " " + content).lower()
    
    categories = {
        'tech': ['technology', 'software', 'ai', 'programming', 'developer', 'startup', 'tech'],
        'business': ['business', 'market', 'economy', 'finance', 'investment', 'trade'],
        'news': ['news', 'politics', 'world', 'election', 'government', 'breaking'],
        'lifestyle': ['health', 'fitness', 'food', 'travel', 'wellness', 'lifestyle'],
        'culture': ['art', 'music', 'film', 'book', 'culture', 'entertainment']
    }
    
    scores = {}
    for category, keywords in categories.items():
        scores[category] = sum(1 for keyword in keywords if keyword in text)
    
    if max(scores.values()) > 0:
        return max(scores, key=scores.get)
    return 'general'

# ============================================================================
# AI SUMMARIZATION - Multiple Providers
# ============================================================================

def summarize_with_openai(content):
    """
    OpenAI (ChatGPT) - GPT-4o-mini
    Cost: ~$0.15 per 1M input tokens (~$0.01-0.05 per summary)
    Speed: Fast
    Quality: Excellent
    """
    try:
        import openai
        
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that creates concise 2-3 sentence summaries of newsletter articles."},
                {"role": "user", "content": f"Summarize this newsletter content in 2-3 sentences:\n\n{content[:3000]}"}
            ],
            max_tokens=150,
            temperature=0.5
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"  OpenAI error: {e}")
        return "Summary unavailable"

def summarize_with_claude(content):
    """
    Anthropic (Claude) - Claude 3.5 Haiku
    Cost: ~$0.25 per 1M input tokens (~$0.01-0.05 per summary)
    Speed: Very Fast
    Quality: Excellent
    """
    try:
        import anthropic
        
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        message = client.messages.create(
            model="claude-3-5-haiku-20241022",  # Fastest, cheapest Claude
            max_tokens=150,
            messages=[{
                "role": "user",
                "content": f"Summarize this newsletter content in 2-3 sentences:\n\n{content[:3000]}"
            }]
        )
        return message.content[0].text
    except Exception as e:
        print(f"  Claude error: {e}")
        return "Summary unavailable"

def summarize_with_gemini(content):
    """
    Google (Gemini) - Gemini 1.5 Flash
    Cost: FREE up to 15 requests/minute, then ~$0.075 per 1M tokens
    Speed: Very Fast
    Quality: Excellent
    Note: Best for budget! Free tier is generous.
    """
    try:
        import google.generativeai as genai
        
        genai.configure(api_key=GOOGLE_API_KEY)
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        prompt = f"Summarize this newsletter content in 2-3 sentences:\n\n{content[:3000]}"
        response = model.generate_content(prompt)
        
        return response.text
    except Exception as e:
        print(f"  Gemini error: {e}")
        return "Summary unavailable"

def summarize_with_deepseek(content):
    """
    DeepSeek AI - DeepSeek-Chat
    Cost: ~$0.14 per 1M input tokens (~$0.01-0.03 per summary)
    Speed: Fast
    Quality: Very Good (competitive with GPT-4)
    Note: Good balance of cost and quality
    """
    try:
        import openai
        
        # DeepSeek uses OpenAI-compatible API
        client = openai.OpenAI(
            api_key=DEEPSEEK_API_KEY,
            base_url="https://api.deepseek.com"  # DeepSeek endpoint
        )
        
        response = client.chat.completions.create(
            model="deepseek-chat",  # Main model - good for general content
            messages=[
                {"role": "system", "content": "You are a helpful assistant that creates concise 2-3 sentence summaries of newsletter articles."},
                {"role": "user", "content": f"Summarize this newsletter content in 2-3 sentences:\n\n{content[:3000]}"}
            ],
            max_tokens=150,
            temperature=0.5
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"  DeepSeek error: {e}")
        return "Summary unavailable"

def summarize_content(content, provider=None):
    """
    Main summarization function - routes to chosen AI provider
    """
    if provider is None:
        provider = AI_PROVIDER
    
    print(f"  Using {provider.upper()} for summarization...")
    
    if provider == "openai":
        return summarize_with_openai(content)
    elif provider == "claude":
        return summarize_with_claude(content)
    elif provider == "gemini":
        return summarize_with_gemini(content)
    elif provider == "deepseek":
        return summarize_with_deepseek(content)
    else:
        return "Unknown AI provider"

# ============================================================================
# Main Processing Functions
# ============================================================================

def fetch_newsletters():
    """Fetch unread newsletters from Gmail"""
    mail = connect_gmail()
    if not mail:
        return
    
    mail.select('inbox')
    
    # Search for unread emails
    status, messages = mail.search(None, 'UNSEEN')
    
    if status != 'OK':
        print("No new messages")
        return
    
    email_ids = messages[0].split()
    print(f"Found {len(email_ids)} unread emails")
    
    conn = sqlite3.connect('newsletters.db')
    c = conn.cursor()
    
    for email_id in email_ids[:10]:  # Process max 10 at a time
        try:
            # Fetch email
            status, msg_data = mail.fetch(email_id, '(RFC822)')
            
            if status != 'OK':
                continue
                
            # Parse email
            email_body = msg_data[0][1]
            message = email.message_from_bytes(email_body)
            
            # Get subject
            subject = decode_header(message['Subject'])[0][0]
            if isinstance(subject, bytes):
                subject = subject.decode()
            
            sender = message.get('From', '')
            date = message.get('Date', '')
            
            print(f"\nProcessing: {subject[:50]}...")
            
            # Extract content
            content = ""
            if message.is_multipart():
                for part in message.walk():
                    if part.get_content_type() == 'text/html':
                        html = part.get_payload(decode=True).decode('utf-8', errors='ignore')
                        content = clean_html(html)
                        break
                    elif part.get_content_type() == 'text/plain' and not content:
                        content = part.get_payload(decode=True).decode('utf-8', errors='ignore')
            else:
                content = message.get_payload(decode=True).decode('utf-8', errors='ignore')
            
            # Process content
            category = categorize_content(subject, content)
            print(f"  Category: {category}")
            
            # Generate summary using chosen AI
            summary = summarize_content(content)
            print(f"  Summary: {summary[:100]}...")
            
            # Save to database
            c.execute('''INSERT INTO newsletters 
                        (subject, sender, received_date, content, category, summary, ai_provider, processed)
                        VALUES (?, ?, ?, ?, ?, ?, ?, 1)''',
                     (subject, sender, date, content[:5000], category, summary, AI_PROVIDER))
            
            conn.commit()
            
            # Small delay to avoid rate limits
            time.sleep(1)
            
        except Exception as e:
            print(f"  Error processing email: {e}")
            continue
    
    conn.close()
    mail.close()
    mail.logout()
    print("\n✓ Processing complete!")

def generate_digest(category=None):
    """Generate a digest of recent newsletters"""
    conn = sqlite3.connect('newsletters.db')
    c = conn.cursor()
    
    if category:
        c.execute('''SELECT subject, sender, summary, category, ai_provider, received_date 
                    FROM newsletters 
                    WHERE category = ? 
                    ORDER BY id DESC LIMIT 20''', (category,))
    else:
        c.execute('''SELECT subject, sender, summary, category, ai_provider, received_date 
                    FROM newsletters 
                    ORDER BY id DESC LIMIT 20''')
    
    results = c.fetchall()
    conn.close()
    
    if not results:
        print("No newsletters found")
        return
    
    print("\n" + "="*60)
    print(f"NEWSLETTER DIGEST{' - ' + category.upper() if category else ''}")
    print("="*60 + "\n")
    
    current_category = None
    for subject, sender, summary, cat, ai_provider, date in results:
        if cat != current_category:
            print(f"\n── {cat.upper()} ──")
            current_category = cat
        
        print(f"\n📰 {subject}")
        print(f"   From: {sender}")
        print(f"   {summary}")
        print(f"   [via {ai_provider}]")
    
    print("\n" + "="*60)

def compare_ai_providers(content_sample):
    """
    Test all three AI providers on the same content
    Useful for choosing which one you prefer!
    """
    print("\n" + "="*60)
    print("AI PROVIDER COMPARISON")
    print("="*60 + "\n")
    
    providers = []
    if OPENAI_API_KEY:
        providers.append("openai")
    if ANTHROPIC_API_KEY:
        providers.append("claude")
    if GOOGLE_API_KEY:
        providers.append("gemini")
    
    if not providers:
        print("No API keys configured! Please add at least one API key.")
        return
    
    for provider in providers:
        print(f"\n{provider.upper()}:")
        print("-" * 40)
        summary = summarize_content(content_sample, provider)
        print(summary)
        time.sleep(2)  # Be nice to APIs

if __name__ == "__main__":
    print("Newsletter Aggregator - Multi-AI Support")
    print("="*60)
    print(f"Current AI Provider: {AI_PROVIDER.upper()}")
    print("="*60)
    
    # Initialize database
    init_database()
    
    # Fetch and process newsletters
    print("\n1. Fetching newsletters from Gmail...")
    fetch_newsletters()
    
    # Generate digest
    print("\n2. Generating digest...")
    generate_digest()
    
    # Optional: Compare AI providers
    # Uncomment to test all providers:
    # sample = "Your newsletter content here..."
    # compare_ai_providers(sample)
