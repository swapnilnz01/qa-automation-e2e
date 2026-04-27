from playwright.sync_api import Page
from pages.base_page import BasePage
from utils.logger import get_logger

logger = get_logger(__name__)


class LoginPage(BasePage):
    """
    Page Object for the Login page.
    Add your actual selectors here. Prefer data-testid > aria > CSS > XPath (in that order).
    """

    def __init__(self, page: Page):
        super().__init__(page)

        # Locators - use stable selectors. Avoid positional CSS where possible.
        self.username_field = page.get_by_test_id("username")           # Preferred
        self.password_field = page.get_by_test_id("password")           # Preferred
        self.login_button = page.get_by_role("button", name="Log in")   # ARIA role
        self.error_message = page.locator("[data-testid='login-error']")
        self.forgot_password_link = page.get_by_text("Forgot password?")

    def login(self, username: str, password: str):
        """Perform login with given credentials."""
        logger.info(f"Attempting login for user: '{username}'")
        self.fill(self.username_field, username, field_name="Username")
        self.fill(self.password_field, password, field_name="Password")
        self.click(self.login_button, element_name="Login Button")
        logger.info("Login form submitted")

    def login_and_verify(self, username: str, password: str, expected_url: str):
        """Login and assert successful redirect."""
        self.login(username, password)
        self.wait_for_url(expected_url)
        logger.info(f"✅ Login successful. Redirected to: {self.get_current_url()}")

    def get_error_message(self) -> str:
        return self.get_text(self.error_message, element_name="Login Error")

    def is_error_displayed(self) -> bool:
        return self.is_visible(self.error_message)
