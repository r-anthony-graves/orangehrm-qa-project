from playwright.sync_api import Locator, expect

from pages.base_page import BasePage


class AdminPage(BasePage):
    """Page object for Admin > User Management > Users (system users)."""

    LIST_URL = "/web/index.php/admin/viewSystemUsers"
    ADD_URL = "/web/index.php/admin/saveSystemUser"

    def open_users(self):
        self.page.goto(self.LIST_URL, wait_until="domcontentloaded")
        self.verify_heading("User Management")
        expect(self.page.get_by_role("button", name="Search")).to_be_visible()

    def open_add_user(self):
        self.page.goto(self.ADD_URL, wait_until="domcontentloaded")
        self.verify_heading("Add User")

    def field(self, label: str) -> Locator:
        """The form group (label + control) whose label is exactly ``label``."""
        return self.page.locator(".oxd-input-group").filter(
            has=self.page.get_by_text(label, exact=True)
        )

    def fill_text(self, label: str, value: str):
        self.field(label).locator("input").fill(value)

    def select_option(self, label: str, option: str):
        self.field(label).locator(".oxd-select-text").click()
        self.page.get_by_role("option", name=option, exact=True).click()

    def pick_employee(self, name: str):
        """Type into the Employee Name autocomplete and choose the first suggestion."""
        self.field("Employee Name").locator("input").fill(name)
        self.page.get_by_role("option").first.click()

    # --- list ---
    def search_username(self, username: str):
        self.fill_text("Username", username)
        self.click_button("Search")

    def reset_search(self):
        self.click_button("Reset")

    @property
    def result_rows(self) -> Locator:
        return self.page.locator(".oxd-table-body .oxd-table-card")

    def verify_user_listed(self, username: str):
        expect(self.result_rows.filter(has_text=username).first).to_be_visible()

    def verify_no_records(self):
        expect(self.page.get_by_text("No Records Found").first).to_be_visible()

    # --- add form ---
    def fill_passwords(self, password: str, confirmation: str):
        self.page.locator("input[type='password']").nth(0).fill(password)
        self.page.locator("input[type='password']").nth(1).fill(confirmation)
