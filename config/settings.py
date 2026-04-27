import configparser
import os
from dotenv import load_dotenv
from utils.logger import get_logger

logger = get_logger(__name__)

load_dotenv()  # Load .env for local dev; GitHub Secrets override in CI

CONFIG_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "environments.ini")


class Config:
    """
    Reads environment-specific settings from environments.ini.
    Sensitive values (passwords, tokens) are always pulled from environment variables.
    """

    def __init__(self, env: str = None):
        self.env = env or os.getenv("TEST_ENV", "staging")
        self._config = configparser.ConfigParser()
        self._config.read(CONFIG_PATH)

        if self.env not in self._config:
            raise ValueError(f"Environment '{self.env}' not found in environments.ini. "
                             f"Available: {list(self._config.sections())}")

        logger.info(f"Config loaded for environment: {self.env}")

    def get(self, key: str) -> str:
        return self._config[self.env].get(key, "")

    @property
    def base_url(self) -> str:
        return self.get("base_url")

    @property
    def api_base_url(self) -> str:
        return self.get("api_base_url")

    @property
    def browser(self) -> str:
        return self.get("browser") or "chromium"

    @property
    def headless(self) -> bool:
        return self.get("headless").lower() == "true"

    @property
    def timeout(self) -> int:
        return int(self.get("timeout") or 30000)

    @property
    def username(self) -> str:
        """Always read from env var - never hardcoded."""
        return os.getenv("TEST_USERNAME", "")

    @property
    def password(self) -> str:
        """Always read from env var - never hardcoded."""
        return os.getenv("TEST_PASSWORD", "")

    @property
    def api_token(self) -> str:
        """Always read from env var - never hardcoded."""
        return os.getenv("API_TOKEN", "")
