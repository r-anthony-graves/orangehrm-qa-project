import os
from pathlib import Path
from datetime import datetime

import pytest
from dotenv import load_dotenv


load_dotenv()

SCREENSHOT_DIR = Path("artifacts/screenshots")
SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="session")
def mock_data():
    """Central mock data used by the UI tests."""
    return {
        "base_url": os.getenv("BASE_URL", "https://opensource-demo.orangehrmlive.com"),
        "users": {
            "valid_admin": {
                "username": os.getenv("ORANGEHRM_USERNAME", "Admin"),
                "password": os.getenv("ORANGEHRM_PASSWORD", "admin123"),
            },
            "invalid_login": {
                "username": "mock.invalid.user",
                "password": "mock-invalid-password",
            },
            "blank_login": {
                "username": "",
                "password": "",
            },
        },
        "password_validation": {
            "short_password": "abc",
            "mismatched_confirmation": "different",
        },
        "navigation_modules": ["Admin", "PIM", "Leave", "Time", "Recruitment", "My Info"],
    }


@pytest.fixture(scope="session")
def test_config(mock_data):
    """Backward-compatible view of the valid login configuration."""
    valid_admin = mock_data["users"]["valid_admin"]
    return {
        "base_url": mock_data["base_url"],
        "username": valid_admin["username"],
        "password": valid_admin["password"],
    }


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Stores test result status so fixtures can capture failure screenshots."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def screenshot_on_failure(request, page):
    """Automatically captures a screenshot if a test fails."""
    yield

    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        test_name = request.node.name
        screenshot_path = SCREENSHOT_DIR / f"FAILED_{test_name}_{timestamp}.png"
        page.screenshot(path=str(screenshot_path), full_page=True)
