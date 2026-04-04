import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent

BASE_URL = os.getenv("BASE_URL", "https://reqres.in/")
TIMEOUT = int(os.getenv("TIMEOUT", "30"))

TEST_DATA_DIR = PROJECT_ROOT / "TestData"

DEFAULT_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}


def get_base_url():
    """Get base URL from environment variable or use default."""
    return os.getenv("BASE_URL", "https://reqres.in/")


def get_timeout():
    """Get request timeout from environment variable."""
    return int(os.getenv("TIMEOUT", "30"))
