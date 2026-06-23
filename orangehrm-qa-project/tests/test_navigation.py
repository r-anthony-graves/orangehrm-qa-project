from playwright.sync_api import expect

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.screenshot_helper import take_requirement_screenshot


def login_as_admin(page, mock_data):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    valid_admin = mock_data["users"]["valid_admin"]
    login_page.open()
    login_page.login(valid_admin["username"], valid_admin["password"])
    dashboard_page.verify_dashboard_loaded()


def test_pim_navigation(page, mock_data):
    login_as_admin(page, mock_data)

    page.get_by_text("PIM", exact=True).click()
    expect(page.get_by_role("heading", name="PIM")).to_be_visible()

    take_requirement_screenshot(page, "REQ-3.1", "TC-PIM-001", "pim_navigation")


def test_admin_navigation(page, mock_data):
    login_as_admin(page, mock_data)

    page.get_by_text("Admin", exact=True).click()
    expect(page.get_by_role("heading", name="Admin")).to_be_visible()

    take_requirement_screenshot(page, "REQ-4.1", "TC-ADMIN-001", "admin_navigation")


def test_logout(page, mock_data):
    login_page = LoginPage(page)
    dashboard_page = DashboardPage(page)
    valid_admin = mock_data["users"]["valid_admin"]

    login_page.open()
    login_page.login(valid_admin["username"], valid_admin["password"])
    dashboard_page.verify_dashboard_loaded()

    dashboard_page.logout()
    login_page.verify_login_page_visible()

    take_requirement_screenshot(page, "REQ-10.1", "TC-LOGOUT-001", "logout_success")
