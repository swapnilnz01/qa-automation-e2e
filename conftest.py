import pytest
from playwright.sync_api import sync_playwright, Browser, BrowserContext, Page
from config.settings import Config
from utils.logger import get_logger

logger = get_logger(__name__)


# ─────────────────────────────────────────────
# Config Fixture
# ─────────────────────────────────────────────

@pytest.fixture(scope="session")
def config() -> Config:
    """Load environment config once per test session."""
    cfg = Config()
    logger.info(f"Test session started | ENV: {cfg.env} | URL: {cfg.base_url}")
    return cfg


# ─────────────────────────────────────────────
# Browser Fixtures
# ─────────────────────────────────────────────

@pytest.fixture(scope="session")
def browser_instance(config: Config):
    """Launch browser once per session."""
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, config.browser)
        browser: Browser = browser_type.launch(headless=config.headless)
        logger.info(f"Browser launched: {config.browser} | headless={config.headless}")
        yield browser
        browser.close()
        logger.info("Browser closed")


@pytest.fixture(scope="function")
def context(browser_instance: Browser, config: Config) -> BrowserContext:
    """Fresh browser context per test - clean cookies and storage."""
    ctx = browser_instance.new_context(
        base_url=config.base_url,
        viewport={"width": 1920, "height": 1080},
        record_video_dir="reports/videos/" if not config.headless else None
    )
    ctx.set_default_timeout(config.timeout)
    yield ctx
    ctx.close()


@pytest.fixture(scope="function")
def page(context: BrowserContext) -> Page:
    """Fresh page per test."""
    pg = context.new_page()
    yield pg
    pg.close()


# ─────────────────────────────────────────────
# Authenticated Page Fixture
# ─────────────────────────────────────────────

@pytest.fixture(scope="function")
def authenticated_page(page: Page, config: Config) -> Page:
    """
    Returns a page that is already logged in.
    Uses credentials from environment variables (never hardcoded).
    """
    from pages.ui.login_page import LoginPage

    logger.info("Setting up authenticated session")
    login = LoginPage(page)
    login.navigate_to(f"{config.base_url}/login")
    login.login_and_verify(
        username=config.username,
        password=config.password,
        expected_url="/dashboard"
    )
    return page


# ─────────────────────────────────────────────
# Hooks
# ─────────────────────────────────────────────

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Take screenshot on test failure."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            screenshot_path = f"reports/{item.name}_FAILED.png"
            page.screenshot(path=screenshot_path)
            logger.error(f"Test FAILED: {item.name} | Screenshot: {screenshot_path}")
