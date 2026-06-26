from playwright.sync_api import Page, expect


class BasePage:
    """Base page shared by all page object classes.

    Holds the generic UI interactions (clicking buttons, asserting headings and
    required-field validation) that the concrete pages and tests rely on, so each
    page object can stay focused on its own page-specific locators.
    """

    def __init__(self, page: Page):
        self.page = page

    def click_button(self, name: str):
        """Click a button by its accessible name."""
        self.page.get_by_role("button", name=name).first.click()

    def verify_heading(self, heading_name: str, exact: bool = False):
        """Assert that a page heading with the given name is visible."""
        expect(
            self.page.get_by_role("heading", name=heading_name, exact=exact)
        ).to_be_visible()

    def verify_required_field_error(self):
        """Assert that at least one 'Required' field validation message is shown."""
        expect(self.page.get_by_text("Required").first).to_be_visible()
