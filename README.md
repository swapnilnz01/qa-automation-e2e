# QA Automation Framework
**Stack:** Python · Playwright · pytest · Page Object Model · GitHub Actions**

---

## Project Structure

```
qa-framework/
├── .github/workflows/       # CI/CD pipeline
├── config/
│   ├── environments.ini     # URLs, browser, timeout per env
│   └── settings.py          # Config manager (reads env vars for secrets)
├── data/
│   └── users.csv            # Test data (CSV, no secrets here)
├── pages/
│   ├── base_page.py         # Base POM with all helpers, retry, logging
│   └── ui/                  # One file per page
├── tests/
│   ├── ui/                  # UI test files
│   └── api/                 # API test files
├── utils/
│   ├── logger.py            # Centralized logging
│   ├── assertions.py        # Custom assertion wrappers
│   └── data_reader.py       # CSV reader
├── reports/                 # HTML reports + screenshots (gitignored)
├── logs/                    # Log files (gitignored)
├── conftest.py              # pytest fixtures (browser, page, config)
├── pytest.ini               # pytest config + markers
└── requirements.txt
```

---

## Setup

```bash
# 1. Clone and navigate
git clone <your-repo-url>
cd qa-framework

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
playwright install chromium

# 4. Set up environment variables
cp .env.example .env
# Edit .env with your actual credentials (never commit this file)
```

---

## Running Tests

```bash
# Run smoke tests (default)
pytest -m smoke

# Run all UI tests
pytest -m ui

# Run against a specific environment
TEST_ENV=dev pytest -m smoke

# Run regression suite
pytest -m regression

# Run with headed browser (visible)
TEST_ENV=dev pytest -m smoke  # headless=false for dev in environments.ini

# Run specific test file
pytest tests/ui/test_login.py -v
```

---

## Secrets Management

| Where | How |
|---|---|
| Local dev | `.env` file (gitignored) |
| CI/CD | GitHub Secrets → injected as env vars |

**GitHub Secrets to configure:**
- `TEST_USERNAME`
- `TEST_PASSWORD`
- `API_TOKEN`

---

## Adding a New Page

1. Create `pages/ui/your_page.py`
2. Inherit from `BasePage`
3. Define locators using stable selectors (prefer `data-testid` → ARIA roles → CSS)
4. Add interaction methods using `self.click()`, `self.fill()` etc.

---

## CI/CD Pipeline

The pipeline runs automatically on:
- Push to `main` or `develop`
- Pull requests
- Daily schedule (2 AM UTC) - full regression

Manually trigger via GitHub Actions with choice of environment and test suite.
