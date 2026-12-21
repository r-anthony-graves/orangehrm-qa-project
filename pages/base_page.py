from contextlib import contextmanager
from datetime import date
from typing import Iterator

from playwright.sync_api import Locator, Page, expect
from utils.settle import settle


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

    def field(self, label: str) -> Locator:
        """The form group (label + control) whose label is exactly ``label``."""
        return self.page.locator(".oxd-input-group").filter(
            has=self.page.get_by_text(label, exact=True)
        )

    def fill_text(self, label: str, value: str):
        self.field(label).locator("input").fill(value)

    def verify_saved_toast(self):
        """Assert the 'Successfully Saved/Updated' toast OrangeHRM shows after a save."""
        expect(self.page.get_by_text("Successfully").first).to_be_visible()

    # --- form controls ---
    def select_option(self, label: str, option: str | None = None):
        """Choose ``option`` in a dropdown, or its first real choice when no option is given."""
        self.field(label).locator(".oxd-select-text").click()
        options = self.page.get_by_role("option")
        if option is None:
            options.filter(has_not_text="-- Select --").first.click()
        else:
            self.page.get_by_role("option", name=option, exact=True).click()

    def pick_suggestion(self, label: str, text: str):
        """Type into an autocomplete and click the suggestion containing ``text``.

        Suggestions are fetched while typing. Without clicking one, the field stays "Invalid".
        """
        box = self.field(label).locator("input")
        box.click()
        box.press_sequentially(text, delay=30)
        self.page.get_by_role("option").filter(has_text=text).first.click()

    def set_date(self, label: str, value: date):
        self.field(label).locator("input").fill(value.isoformat())
        # Clicking away commits the value and closes the date picker. Pressing Tab would also open
        # the next field when that is a dropdown.
        self.field(label).locator("label").click()

    def field_error(self, label: str) -> Locator:
        """The validation message under the field labelled ``label``."""
        return self.field(label).locator(".oxd-input-field-error-message")

    # --- tables ---
    def rows(self, text: str | None = None) -> Locator:
        """Table rows, or only those containing ``text``."""
        rows = self.page.locator(".oxd-table-body .oxd-table-card")
        return rows if text is None else rows.filter(has_text=text)

    def click_row_icon(self, text: str, icon: str):
        """Click an action icon (for example ``bi-trash``) in the row containing ``text``."""
        self.rows(text).first.locator(f"button:has(.{icon})").click()

    def edit_row(self, text: str):
        """Open the row's edit form and wait for its stored values.

        The form first appears empty and is then filled from an API call, which would overwrite
        anything typed before it.
        """
        with self.page.expect_response(lambda r: "/api/v2/" in r.url and r.request.method == "GET"):
            self.click_row_icon(text, "bi-pencil-fill")
        settle(self.page)
        expect(self.page.locator(".oxd-form-loader")).to_have_count(0)

    def confirm_delete(self):
        self.page.get_by_role("button", name="Yes, Delete").click()
        self.verify_toast("Successfully Deleted")

    def verify_toast(self, text: str):
        expect(self.page.locator(".oxd-toast").filter(has_text=text).first).to_be_visible()

    def verify_no_records(self):
        expect(self.page.get_by_text("No Records Found").first).to_be_visible()

    def go(self, path: str, data: str | None = None) -> "BasePage":
        """Open a screen by its path under index.php and wait for its data.

        ``data`` is the API path the screen loads its content from, such as
        ``pim/employee/7/contact-details`` or ``buzz/feed``. Give it before typing into the screen:
        what arrives redraws the form, and anything typed before is lost. Under load, network idle
        can come before the app has even asked for its data (see utils/settle.py).
        """
        if data is None:
            self.page.goto(f"/web/index.php/{path}")
            settle(self.page)
            return self
        with self.page.expect_response(
                lambda r: r.request.method == "GET" and r.url.split("?")[0].endswith(f"/api/v2/{data}")):
            self.page.goto(f"/web/index.php/{path}")
            settle(self.page)
        expect(self.page.locator(".oxd-form-loader")).to_have_count(0)
        expect(self.page.locator(".oxd-loading-spinner")).to_have_count(0)
        return self

    @contextmanager
    def list_loads(self, api_path: str) -> Iterator[None]:
        """Wait until a list, opened inside the ``with`` block, has loaded its data from ``api_path``.

        Searching earlier is unsafe: when the first, unfiltered reply arrives late, it replaces the search result.
        """
        with self.page.expect_response(
                lambda r: r.request.method == "GET" and r.url.split("?")[0].endswith(f"/api/v2/{api_path}")):
            yield
        expect(self.page.locator(".oxd-loading-spinner")).to_have_count(0)

    def save(self, button: str = "Save", toast: str = "Successfully"):
        self.click_button(button)
        self.verify_toast(toast)
