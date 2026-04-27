from playwright.sync_api import Page, Locator, expect
from utils.logger import get_logger

logger = get_logger(__name__)


class CustomAssertions:
    """
    Wrapper around Playwright's expect() with added logging and meaningful error messages.
    Use this instead of raw expect() calls in your tests.
    """

    def __init__(self, page: Page):
        self.page = page

    def assert_element_visible(self, locator: Locator, element_name: str = "Element"):
        logger.info(f"Asserting '{element_name}' is visible")
        try:
            expect(locator).to_be_visible()
            logger.debug(f"✅ '{element_name}' is visible")
        except AssertionError:
            logger.error(f"❌ '{element_name}' is NOT visible")
            raise

    def assert_element_hidden(self, locator: Locator, element_name: str = "Element"):
        logger.info(f"Asserting '{element_name}' is hidden")
        try:
            expect(locator).to_be_hidden()
            logger.debug(f"✅ '{element_name}' is hidden")
        except AssertionError:
            logger.error(f"❌ '{element_name}' is still visible")
            raise

    def assert_text_equals(self, locator: Locator, expected_text: str, element_name: str = "Element"):
        logger.info(f"Asserting '{element_name}' has text: '{expected_text}'")
        try:
            expect(locator).to_have_text(expected_text)
            logger.debug(f"✅ Text matches: '{expected_text}'")
        except AssertionError:
            actual = locator.text_content()
            logger.error(f"❌ Text mismatch on '{element_name}'. Expected: '{expected_text}' | Actual: '{actual}'")
            raise

    def assert_text_contains(self, locator: Locator, partial_text: str, element_name: str = "Element"):
        logger.info(f"Asserting '{element_name}' contains text: '{partial_text}'")
        try:
            expect(locator).to_contain_text(partial_text)
            logger.debug(f"✅ '{element_name}' contains: '{partial_text}'")
        except AssertionError:
            actual = locator.text_content()
            logger.error(f"❌ '{element_name}' does not contain '{partial_text}'. Actual: '{actual}'")
            raise

    def assert_url_contains(self, partial_url: str):
        logger.info(f"Asserting URL contains: '{partial_url}'")
        try:
            expect(self.page).to_have_url(partial_url)
            logger.debug(f"✅ URL contains: '{partial_url}'")
        except AssertionError:
            actual_url = self.page.url
            logger.error(f"❌ URL mismatch. Expected to contain: '{partial_url}' | Actual: '{actual_url}'")
            raise

    def assert_element_enabled(self, locator: Locator, element_name: str = "Element"):
        logger.info(f"Asserting '{element_name}' is enabled")
        try:
            expect(locator).to_be_enabled()
            logger.debug(f"✅ '{element_name}' is enabled")
        except AssertionError:
            logger.error(f"❌ '{element_name}' is disabled/not interactable")
            raise

    def assert_element_disabled(self, locator: Locator, element_name: str = "Element"):
        logger.info(f"Asserting '{element_name}' is disabled")
        try:
            expect(locator).to_be_disabled()
            logger.debug(f"✅ '{element_name}' is disabled")
        except AssertionError:
            logger.error(f"❌ '{element_name}' is NOT disabled")
            raise

    def assert_input_value(self, locator: Locator, expected_value: str, field_name: str = "Field"):
        logger.info(f"Asserting '{field_name}' has value: '{expected_value}'")
        try:
            expect(locator).to_have_value(expected_value)
            logger.debug(f"✅ '{field_name}' value matches: '{expected_value}'")
        except AssertionError:
            actual = locator.input_value()
            logger.error(f"❌ '{field_name}' value mismatch. Expected: '{expected_value}' | Actual: '{actual}'")
            raise

    def assert_page_title(self, expected_title: str):
        logger.info(f"Asserting page title: '{expected_title}'")
        try:
            expect(self.page).to_have_title(expected_title)
            logger.debug(f"✅ Page title matches: '{expected_title}'")
        except AssertionError:
            actual_title = self.page.title()
            logger.error(f"❌ Page title mismatch. Expected: '{expected_title}' | Actual: '{actual_title}'")
            raise

    def assert_count(self, locator: Locator, expected_count: int, element_name: str = "Elements"):
        logger.info(f"Asserting '{element_name}' count is {expected_count}")
        try:
            expect(locator).to_have_count(expected_count)
            logger.debug(f"✅ '{element_name}' count is {expected_count}")
        except AssertionError:
            actual_count = locator.count()
            logger.error(f"❌ '{element_name}' count mismatch. Expected: {expected_count} | Actual: {actual_count}")
            raise
