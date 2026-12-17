from playwright.sync_api import Locator, expect

from pages.base_page import BasePage


class AdminPage(BasePage):
    """Page object for Admin > User Management > Users (system users)."""

    LIST_URL = "/web/index.php/admin/viewSystemUsers"
    LIST_API = "admin/users"
    ADD_URL = "/web/index.php/admin/saveSystemUser"

    def open_users(self):
        with self.list_loads(self.LIST_API):
            self.page.goto(self.LIST_URL, wait_until="domcontentloaded")
        self.verify_heading("User Management")
        expect(self.page.get_by_role("button", name="Search")).to_be_visible()

    def open_add_user(self):
        self.page.goto(self.ADD_URL, wait_until="domcontentloaded")
        self.verify_heading("Add User")

    def select_option(self, label: str, option: str):
        self.field(label).locator(".oxd-select-text").click()
        self.page.get_by_role("option", name=option, exact=True).click()

    def pick_employee(self, first_name: str, last_name: str):
        """Type into the Employee Name autocomplete and click the suggestion for this employee.

        The suggestions are fetched while typing, so keys are typed one by one and the matching
        option is waited for. Without clicking an option the field stays "Invalid".
        """
        box = self.field("Employee Name").locator("input")
        box.click()
        box.press_sequentially(first_name, delay=50)
        option = self.page.get_by_role("option").filter(has_text=first_name).filter(has_text=last_name).first
        option.click()
        expect(self.field("Employee Name").get_by_text("Invalid")).to_have_count(0)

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
