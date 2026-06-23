from playwright.sync_api import expect

from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Page object for OrangeHRM dashboard page."""

    def verify_dashboard_loaded(self):
        expect(self.page.get_by_role("heading", name="Dashboard")).to_be_visible(timeout=15000)

    def open_user_menu(self):
        self.page.locator(".oxd-userdropdown-tab").click()

    def logout(self):
        self.open_user_menu()
        self.page.get_by_text("Logout").click()
