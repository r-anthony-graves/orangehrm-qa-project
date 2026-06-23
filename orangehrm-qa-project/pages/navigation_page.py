from playwright.sync_api import expect

from pages.base_page import BasePage


class NavigationPage(BasePage):
    """Page object for common OrangeHRM navigation actions."""

    def open_module(self, module_name: str):
        self.page.get_by_text(module_name, exact=True).click()

    def verify_heading(self, heading_name: str):
        expect(self.page.get_by_role("heading", name=heading_name)).to_be_visible()
