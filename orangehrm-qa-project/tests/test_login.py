from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.screenshot_helper import take_requirement_screenshot


def test_valid_login(page, mock_data):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    valid_admin = mock_data["users"]["valid_admin"]

    login_page.open()
    take_requirement_screenshot(page, "REQ-1.1", "TC-LOGIN-001", "login_page_before_valid_login")

    login_page.login(valid_admin["username"], valid_admin["password"])
    dashboard_page.verify_dashboard_loaded()

    take_requirement_screenshot(page, "REQ-1.1", "TC-LOGIN-001", "dashboard_after_valid_login")


def test_invalid_login(page, mock_data):
    login_page = LoginPage(page)
    invalid_login = mock_data["users"]["invalid_login"]

    login_page.open()
    take_requirement_screenshot(page, "REQ-1.2", "TC-LOGIN-002", "login_page_before_invalid_login")

    login_page.login(invalid_login["username"], invalid_login["password"])
    login_page.verify_invalid_credentials_message()

    take_requirement_screenshot(page, "REQ-1.2", "TC-LOGIN-002", "invalid_login_error")


def test_required_username_and_password(page, mock_data):
    login_page = LoginPage(page)
    blank_login = mock_data["users"]["blank_login"]

    login_page.open()
    login_page.login(blank_login["username"], blank_login["password"])

    login_page.verify_required_message_visible()
    take_requirement_screenshot(page, "REQ-1.3", "TC-LOGIN-003", "required_login_fields")
