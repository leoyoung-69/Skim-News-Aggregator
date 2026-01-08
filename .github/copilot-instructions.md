# AI Coding Agent Instructions for Newsletter Aggregator

## Project Overview
This is a single-script Python application that aggregates newsletters from Gmail using IMAP, categorizes them with keyword matching, and generates AI-powered summaries using multiple providers (Gemini, Claude, ChatGPT, DeepSeek). Data is stored in a local SQLite database.

## Architecture & Key Components
- **Main Script**: `newsletter_aggregator_multi_ai.py` - Contains all functionality (fetching, processing, AI summarization, database operations)
- **Database**: `newsletters.db` (SQLite) with schema: id, subject, sender, received_date, content, category, summary, ai_provider, processed
- **Setup Verification**: `test_setup.py` - Checks Python version, dependencies, and configuration
- **Configuration**: All settings (Gmail credentials, API keys, AI provider choice) are hardcoded variables at the top of the main script

## Critical Workflows
### Setup Process
```bash
pip install beautifulsoup4 google-generativeai  # Minimum viable setup
python test_setup.py                           # Verify installation
# Edit newsletter_aggregator_multi_ai.py with credentials
python newsletter_aggregator_multi_ai.py       # Run aggregator
```

### Daily Operation
- Fetches unread emails from Gmail IMAP
- Processes max 10 emails per run (configurable in `fetch_newsletters()`)
- Categorizes using keyword matching before AI calls (cost optimization)
- Generates 2-3 sentence summaries using selected AI provider
- Stores results in SQLite database
- Outputs formatted digest to console

### AI Provider Switching
Change `AI_PROVIDER` variable and ensure corresponding API key is set. Each provider has dedicated function (`summarize_with_*`) but unified interface through `summarize_content()`.

## Project-Specific Patterns
### Configuration Management
- **No config files** - All settings are Python variables at script top
- **API keys stored in code** - Not environment variables or secure storage
- **Provider selection** - Single `AI_PROVIDER` string controls routing

### Cost Optimization
- **Free tier first** - Gemini recommended (15 req/min free)
- **Keyword pre-filtering** - Categorize before expensive AI calls
- **Content truncation** - Limit to 3000 chars for AI input
- **Rate limiting** - 1-second delays between API calls

### Data Processing
- **HTML cleaning** - BeautifulSoup removes scripts/styles, extracts text
- **Multipart email handling** - Prefers HTML over plain text when available
- **Error resilience** - Continues processing on individual email failures
- **UTF-8 decoding** - With error='ignore' for robustness

### Database Operations
- **Simple schema** - Single table with all newsletter data
- **No migrations** - Schema created on first run
- **Direct SQL** - No ORM, raw sqlite3 queries
- **Batch processing** - Process and commit one email at a time

## Common Development Tasks
### Adding New AI Provider
1. Add API key variable at top
2. Create `summarize_with_newprovider()` function
3. Add routing logic in `summarize_content()`
4. Update `test_setup.py` package checks

### Modifying Categories
Edit `categorize_content()` function's `categories` dictionary with new keywords.

### Database Queries
Use `sqlite3 newsletters.db` CLI tool for inspection. Common queries in `QUICK_REFERENCE.md`.

## Dependencies & Environment
- **Python 3.7+** required
- **Core deps**: beautifulsoup4 (HTML parsing)
- **AI providers**: google-generativeai, anthropic, openai (choose one minimum)
- **Built-ins**: sqlite3, imaplib, email modules
- **No virtual environment** assumed in guides (but recommended)

## Testing & Validation
- Run `test_setup.py` to verify environment
- Manual testing: Configure with test Gmail account and free API keys
- Database inspection: Use sqlite3 CLI for data verification
- No automated test suite exists

## File Structure Expectations
- Keep single-script architecture (don't split into modules unless major refactoring)
- Update `QUICK_REFERENCE.md` when adding features
- Update `test_setup.py` when adding new dependencies
- Guides are comprehensive but assume beginner users</content>
<parameter name="filePath">d:\Development\Skim-News Aggregator\.github\copilot-instructions.md