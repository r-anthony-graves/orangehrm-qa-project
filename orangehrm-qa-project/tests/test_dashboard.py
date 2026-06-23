from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.screenshot_helper import take_requirement_screenshot


def test_dashboard_loads_after_login(page, mock_data):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    valid_admin = mock_data["users"]["valid_admin"]

    login_page.open()
    login_page.login(valid_admin["username"], valid_admin["password"])

    dashboard_page.verify_dashboard_loaded()
    take_requirement_screenshot(page, "REQ-2.1", "TC-DASH-001", "dashboard_loaded")
