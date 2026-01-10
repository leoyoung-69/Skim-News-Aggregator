import unittest
from unittest.mock import patch, MagicMock, ANY
import sys
import os
from datetime import datetime, timedelta

# Add current directory to path to ensure we can import the module
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import newsletter_aggregator_multi_ai as app

class TestNewsletterAggregator(unittest.TestCase):

    def setUp(self):
        """Reset global configuration to a known state before each test"""
        app.FILTER_SENDERS = []
        app.FILTER_SENDER_DOMAINS = []
        app.FILTER_SUBJECT_KEYWORDS = []
        app.FILTER_DAYS_BACK = 30
        app.FILTER_DATE_SINCE = ""
        app.FILTER_DATE_BEFORE = ""
        app.FILTER_STATUS = "ALL"
        app.EXCLUDE_SENDERS = ["@x.com"]
        app.EXCLUDE_SUBJECT_KEYWORDS = []
        app.GMAIL_USER = "test@gmail.com"
        app.GMAIL_APP_PASSWORD = "password"
        app.OPENAI_API_KEY = "sk-test"
        app.ANTHROPIC_API_KEY = "sk-ant-test"
        app.GOOGLE_API_KEY = "AIza-test"
        app.DEEPSEEK_API_KEY = "sk-deep-test"
        app.AI_PROVIDER = "gemini"

    def test_clean_html(self):
        """Test HTML cleaning functionality"""
        html_content = """
        <html>
            <head><style>body { color: red; }</style></head>
            <body>
                <h1>Newsletter</h1>
                <p>This is a   test.</p>
                <script>console.log('remove me');</script>
                <a href="http://example.com">Link</a>
            </body>
        </html>
        """
        expected_text = "Newsletter This is a test. Link"
        cleaned = app.clean_html(html_content)
        # Normalize whitespace for comparison
        self.assertEqual(" ".join(cleaned.split()), " ".join(expected_text.split()))

    def test_should_exclude_email(self):
        """Test blacklist filtering logic"""
        # Test Sender Exclusion
        app.EXCLUDE_SENDERS = ["spammer.com", "bad-actor"]
        self.assertTrue(app.should_exclude_email("marketing@spammer.com", "Hello"))
        self.assertTrue(app.should_exclude_email("info@bad-actor.net", "Hello"))
        self.assertFalse(app.should_exclude_email("friend@gmail.com", "Hello"))

        # Test Subject Exclusion
        app.EXCLUDE_SUBJECT_KEYWORDS = ["buy now", "discount"]
        self.assertTrue(app.should_exclude_email("shop@store.com", "Huge Discount Inside"))
        self.assertTrue(app.should_exclude_email("shop@store.com", "Buy now and save"))
        self.assertFalse(app.should_exclude_email("shop@store.com", "Weekly Update"))

    def test_categorize_content(self):
        """Test content categorization logic"""
        # Tech
        self.assertEqual(app.categorize_content("Python Update", "New AI features in Python"), "tech")
        # Business
        self.assertEqual(app.categorize_content("Market Watch", "Stocks are up today"), "business")
        # General (fallback)
        self.assertEqual(app.categorize_content("Hello", "Just checking in"), "general")

    def test_build_imap_search_criteria(self):
        """Test IMAP search string construction"""
        # Case 1: Simple defaults
        app.FILTER_STATUS = "UNSEEN"
        app.FILTER_DAYS_BACK = 0
        criteria, desc = app.build_imap_search_criteria()
        self.assertEqual(criteria, "UNSEEN")

        # Case 2: Date filter
        app.FILTER_STATUS = "ALL"
        app.FILTER_DAYS_BACK = 7
        criteria, desc = app.build_imap_search_criteria()
        expected_date = (datetime.now() - timedelta(days=7)).strftime("%d-%b-%Y")
        self.assertIn(f"SINCE {expected_date}", criteria)

        # Case 3: Complex filters
        app.FILTER_DAYS_BACK = 0
        app.FILTER_SENDERS = ["a@b.com"]
        app.FILTER_SUBJECT_KEYWORDS = ["Weekly"]
        criteria, desc = app.build_imap_search_criteria()
        # Expect: ALL FROM "a@b.com" SUBJECT "Weekly"
        self.assertIn('FROM "a@b.com"', criteria)
        self.assertIn('SUBJECT "Weekly"', criteria)

        # Case 4: OR logic
        app.FILTER_SENDERS = ["a@b.com", "c@d.com"]
        criteria, desc = app.build_imap_search_criteria()
        self.assertIn('OR FROM "a@b.com" FROM "c@d.com"', criteria)

    @patch('sqlite3.connect')
    def test_init_database(self, mock_connect):
        """Test database initialization"""
        mock_cursor = MagicMock()
        mock_connect.return_value.cursor.return_value = mock_cursor
        
        app.init_database()
        
        mock_cursor.execute.assert_called_once()
        create_stmt = mock_cursor.execute.call_args[0][0]
        self.assertIn("CREATE TABLE IF NOT EXISTS newsletters", create_stmt)
        mock_connect.return_value.commit.assert_called_once()
        mock_connect.return_value.close.assert_called_once()

    @patch('imaplib.IMAP4_SSL')
    def test_connect_gmail(self, mock_imap):
        """Test Gmail connection"""
        # Success case
        mock_server = MagicMock()
        mock_imap.return_value = mock_server
        
        client = app.connect_gmail()
        
        mock_imap.assert_called_with('imap.gmail.com')
        mock_server.login.assert_called_with("test@gmail.com", "password")
        self.assertEqual(client, mock_server)

        # Failure case (missing creds)
        app.GMAIL_USER = ""
        client = app.connect_gmail()
        self.assertIsNone(client)

    def test_summarize_with_openai(self):
        """Test OpenAI summarization"""
        mock_openai = MagicMock()
        mock_client = MagicMock()
        mock_openai.OpenAI.return_value = mock_client
        mock_response = MagicMock()
        mock_response.choices[0].message.content = "OpenAI Summary"
        mock_client.chat.completions.create.return_value = mock_response

        with patch.dict('sys.modules', {'openai': mock_openai}):
            summary = app.summarize_with_openai("content")
        
        self.assertEqual(summary, "OpenAI Summary")
        mock_client.chat.completions.create.assert_called_with(
            model="gpt-4o-mini",
            messages=ANY,
            max_tokens=150,
            temperature=0.5
        )

    def test_summarize_with_claude(self):
        """Test Claude summarization"""
        mock_anthropic = MagicMock()
        mock_client = MagicMock()
        mock_anthropic.Anthropic.return_value = mock_client
        mock_msg = MagicMock()
        mock_msg.content[0].text = "Claude Summary"
        mock_client.messages.create.return_value = mock_msg

        with patch.dict('sys.modules', {'anthropic': mock_anthropic}):
            summary = app.summarize_with_claude("content")
        
        self.assertEqual(summary, "Claude Summary")
        mock_client.messages.create.assert_called()

    def test_summarize_with_gemini(self):
        """Test Gemini summarization"""
        # Mock the local import of google.genai
        mock_genai = MagicMock()
        mock_client = MagicMock()
        mock_genai.Client.return_value = mock_client
        mock_response = MagicMock()
        mock_response.text = "Gemini Summary"
        mock_client.models.generate_content.return_value = mock_response

        # Use patch.dict to mock sys.modules for the duration of this test
        mock_google = MagicMock()
        mock_google.genai = mock_genai
        with patch.dict('sys.modules', {'google': mock_google, 'google.genai': mock_genai}):
            summary = app.summarize_with_gemini("content")
            self.assertEqual(summary, "Gemini Summary")
            mock_client.models.generate_content.assert_called()

    def test_summarize_content_routing(self):
        """Test that the correct provider function is called"""
        with patch('newsletter_aggregator_multi_ai.summarize_with_deepseek') as mock_deepseek:
            app.summarize_content("text", provider="deepseek")
            mock_deepseek.assert_called_once()

if __name__ == '__main__':
    unittest.main()
