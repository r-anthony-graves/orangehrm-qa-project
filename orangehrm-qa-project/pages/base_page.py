from playwright.sync_api import Page


class BasePage:
    """Base page shared by all page object classes."""

    def __init__(self, page: Page):
        self.page = page
