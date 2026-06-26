import logging

from playwright.sync_api import expect

from pages.base_page import BasePage


logger = logging.getLogger(__name__)


class NavigationPage(BasePage):
    """Page object for the OrangeHRM left-hand side navigation menu."""

    def open_module(self, module_name: str, heading_name: str | None = None):
        """Click a sidebar module and assert its landing heading is visible."""
        self.page.get_by_text(module_name, exact=True).click()
        expect(
            self.page.get_by_role("heading", name=heading_name or module_name, exact=True)
        ).to_be_visible()
        logger.info("opened module: %s", module_name)

    def verify_module_visible(self, module_name: str):
        expect(self.page.get_by_text(module_name, exact=True)).to_be_visible()
