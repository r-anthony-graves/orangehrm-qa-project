import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.navigation_page import NavigationPage
from utils.screenshot_helper import take_requirement_screenshot


@pytest.mark.regression
@pytest.mark.evidence
def test_pim_navigation(logged_in_page):
    nav = NavigationPage(logged_in_page)

    nav.open_module("PIM")

    take_requirement_screenshot(logged_in_page, "REQ-3.1", "TC-PIM-001", "pim_navigation")


@pytest.mark.regression
@pytest.mark.evidence
def test_admin_navigation(logged_in_page):
    nav = NavigationPage(logged_in_page)

    nav.open_module("Admin")

    take_requirement_screenshot(logged_in_page, "REQ-4.1", "TC-ADMIN-001", "admin_navigation")


@pytest.mark.smoke
@pytest.mark.evidence
def test_logout(logged_in_page):
    dashboard_page = DashboardPage(logged_in_page)
    login_page = LoginPage(logged_in_page)

    dashboard_page.logout()
    login_page.verify_login_page_visible()

    take_requirement_screenshot(logged_in_page, "REQ-10.1", "TC-LOGOUT-001", "logout_success")
