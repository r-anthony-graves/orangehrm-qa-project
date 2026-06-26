from playwright.sync_api import expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for OrangeHRM login page."""

    def open(self):
        self.page.goto("/web/index.php/auth/login", wait_until="domcontentloaded")
        self.verify_login_page_visible()

    @property
    def username_input(self):
        return self.page.get_by_placeholder("Username")

    @property
    def password_input(self):
        return self.page.get_by_placeholder("Password")

    @property
    def login_button(self):
        return self.page.get_by_role("button", name="Login")

    def fill_credentials(self, username: str, password: str):
        self.username_input.fill(username)
        self.password_input.fill(password)

    def submit(self):
        self.login_button.click()

    def login(self, username: str, password: str):
        self.fill_credentials(username, password)
        self.submit()

    def verify_login_page_visible(self):
        expect(self.login_button).to_be_visible()

    def verify_invalid_credentials_message(self):
        expect(self.page.get_by_text("Invalid credentials")).to_be_visible()

    def verify_required_message_visible(self):
        expect(self.page.get_by_text("Required").first).to_be_visible()
