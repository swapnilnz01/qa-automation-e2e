import time
from playwright.sync_api import Page, Locator, TimeoutError as PlaywrightTimeoutError
from utils.logger import get_logger
from utils.assertions import CustomAssertions

logger = get_logger(__name__)

DEFAULT_TIMEOUT = 30000  # ms
RETRY_ATTEMPTS = 3
RETRY_DELAY = 1  # seconds


class BasePage:
    """
    Base class for all Page Object Models.
    Contains reusable, stable interaction helpers with built-in retry, logging,
    and error handling. All page classes should inherit from this.
    """

    def __init__(self, page: Page):
        self.page = page
        self.assert_that = CustomAssertions(page)

    # ─────────────────────────────────────────────
    # Navigation
    # ─────────────────────────────────────────────

    def navigate_to(self, url: str):
        logger.info(f"Navigating to: {url}")
        self.page.goto(url, wait_until="domcontentloaded")
        logger.debug(f"Page loaded: {self.page.url}")

    def get_current_url(self) -> str:
        return self.page.url

    def reload_page(self):
        logger.info("Reloading page")
        self.page.reload(wait_until="domcontentloaded")

    # ─────────────────────────────────────────────
    # Element Interaction - with retry logic
    # ─────────────────────────────────────────────

    def click(self, locator: Locator, element_name: str = "element", force: bool = False):
        """Click with retry. Waits for element to be visible and stable before clicking."""
        logger.info(f"Clicking: '{element_name}'")
        for attempt in range(1, RETRY_ATTEMPTS + 1):
            try:
                locator.wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
                locator.click(force=force)
                logger.debug(f"✅ Clicked '{element_name}' on attempt {attempt}")
                return
            except PlaywrightTimeoutError:
                logger.warning(f"Attempt {attempt}/{RETRY_ATTEMPTS} failed for click on '{element_name}'")
                if attempt == RETRY_ATTEMPTS:
                    logger.error(f"❌ Could not click '{element_name}' after {RETRY_ATTEMPTS} attempts")
                    raise
                time.sleep(RETRY_DELAY)

    def fill(self, locator: Locator, value: str, field_name: str = "field"):
        """Clear and fill an input field."""
        logger.info(f"Filling '{field_name}' with value: '{value}'")
        for attempt in range(1, RETRY_ATTEMPTS + 1):
            try:
                locator.wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
                locator.clear()
                locator.fill(value)
                logger.debug(f"✅ Filled '{field_name}' on attempt {attempt}")
                return
            except PlaywrightTimeoutError:
                logger.warning(f"Attempt {attempt}/{RETRY_ATTEMPTS} failed for fill on '{field_name}'")
                if attempt == RETRY_ATTEMPTS:
                    logger.error(f"❌ Could not fill '{field_name}' after {RETRY_ATTEMPTS} attempts")
                    raise
                time.sleep(RETRY_DELAY)

    def select_option(self, locator: Locator, value: str, field_name: str = "dropdown"):
        """Select a dropdown option by value or label."""
        logger.info(f"Selecting '{value}' from '{field_name}'")
        try:
            locator.wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
            locator.select_option(value)
            logger.debug(f"✅ Selected '{value}' from '{field_name}'")
        except PlaywrightTimeoutError:
            logger.error(f"❌ Could not find dropdown '{field_name}'")
            raise

    def check_checkbox(self, locator: Locator, checkbox_name: str = "checkbox"):
        logger.info(f"Checking: '{checkbox_name}'")
        locator.wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
        if not locator.is_checked():
            locator.check()
            logger.debug(f"✅ Checked '{checkbox_name}'")
        else:
            logger.debug(f"'{checkbox_name}' was already checked")

    def uncheck_checkbox(self, locator: Locator, checkbox_name: str = "checkbox"):
        logger.info(f"Unchecking: '{checkbox_name}'")
        locator.wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
        if locator.is_checked():
            locator.uncheck()
            logger.debug(f"✅ Unchecked '{checkbox_name}'")
        else:
            logger.debug(f"'{checkbox_name}' was already unchecked")

    def get_text(self, locator: Locator, element_name: str = "element") -> str:
        logger.debug(f"Getting text from '{element_name}'")
        locator.wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
        text = locator.text_content().strip()
        logger.debug(f"Text from '{element_name}': '{text}'")
        return text

    def get_input_value(self, locator: Locator, field_name: str = "field") -> str:
        logger.debug(f"Getting value from '{field_name}'")
        return locator.input_value()

    def is_visible(self, locator: Locator) -> bool:
        return locator.is_visible()

    def is_enabled(self, locator: Locator) -> bool:
        return locator.is_enabled()

    def hover(self, locator: Locator, element_name: str = "element"):
        logger.info(f"Hovering over '{element_name}'")
        locator.wait_for(state="visible", timeout=DEFAULT_TIMEOUT)
        locator.hover()

    def press_key(self, key: str):
        logger.info(f"Pressing key: '{key}'")
        self.page.keyboard.press(key)

    def scroll_into_view(self, locator: Locator, element_name: str = "element"):
        logger.info(f"Scrolling '{element_name}' into view")
        locator.scroll_into_view_if_needed()

    def take_screenshot(self, name: str = "screenshot"):
        """Take a screenshot and save it to reports."""
        import os
        screenshot_path = os.path.join("reports", f"{name}_{int(time.time())}.png")
        self.page.screenshot(path=screenshot_path)
        logger.info(f"Screenshot saved: {screenshot_path}")
        return screenshot_path

    # ─────────────────────────────────────────────
    # Wait Helpers
    # ─────────────────────────────────────────────

    def wait_for_element(self, locator: Locator, state: str = "visible", timeout: int = DEFAULT_TIMEOUT):
        logger.debug(f"Waiting for element to be '{state}'")
        locator.wait_for(state=state, timeout=timeout)

    def wait_for_url(self, url_pattern: str, timeout: int = DEFAULT_TIMEOUT):
        logger.debug(f"Waiting for URL to contain: '{url_pattern}'")
        self.page.wait_for_url(url_pattern, timeout=timeout)

    def wait_for_load_state(self, state: str = "networkidle"):
        logger.debug(f"Waiting for load state: '{state}'")
        self.page.wait_for_load_state(state)
