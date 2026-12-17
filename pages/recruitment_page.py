from playwright.sync_api import Locator, expect

from pages.base_page import BasePage


class RecruitmentPage(BasePage):
    """Page object for Recruitment > Candidates."""

    LIST_URL = "/web/index.php/recruitment/viewCandidates"
    ADD_URL = "/web/index.php/recruitment/addCandidate"

    def open_candidates(self):
        with self.list_loads("recruitment/candidates"):
            self.page.goto(self.LIST_URL, wait_until="domcontentloaded")
        self.verify_heading("Candidates")
        expect(self.page.get_by_role("button", name="Search")).to_be_visible()

    def open_add_candidate(self):
        self.page.goto(self.ADD_URL, wait_until="domcontentloaded")
        self.verify_heading("Add Candidate")

    def fill_candidate(self, first: str, last: str, email: str):
        self.page.get_by_placeholder("First Name").fill(first)
        self.page.get_by_placeholder("Last Name").fill(last)
        self.field("Email").locator("input").fill(email)

    @property
    def result_rows(self) -> Locator:
        return self.page.locator(".oxd-table-body .oxd-table-card")

    def verify_no_records(self):
        expect(self.page.get_by_text("No Records Found").first).to_be_visible()
