"""Directory, Buzz and Maintenance."""

from __future__ import annotations

from datetime import date

import pytest
from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from utils.api_client import API, expect_status, get_json
from utils.settle import settle

pytestmark = [pytest.mark.e2e, pytest.mark.regression]


# --- Directory ---

def test_directory_finds_an_employee(logged_in_page, hire):
    person = hire()
    directory = BasePage(logged_in_page).go("directory/viewDirectory")
    directory.pick_suggestion("Employee Name", person.first)
    directory.click_button("Search")
    cards = logged_in_page.locator(".orangehrm-directory-card")
    expect(cards).to_have_count(1)
    expect(cards).to_contain_text(person.last)


def test_directory_filters_by_job_title(logged_in_page, api_admin):
    employee = get_json(api_admin, "pim/employees", nameOrId="SEED0005", model="detailed")["data"][0]
    title = employee["jobTitle"]
    expected = get_json(api_admin, "directory/employees", jobTitleId=title["id"])["meta"]["total"]
    directory = BasePage(logged_in_page).go("directory/viewDirectory")
    directory.select_option("Job Title", title["title"])
    directory.click_button("Search")
    cards = logged_in_page.locator(".orangehrm-directory-card")
    expect(cards).to_have_count(expected)
    for card in cards.all():
        expect(card).to_contain_text(title["title"])


# --- Buzz ---

def _card(page: Page, text: str):
    return page.locator(".orangehrm-buzz").filter(has_text=text).first


def _post(page: Page, text: str) -> None:
    buzz = BasePage(page).go("buzz/viewBuzz", data="buzz/feed")  # the feed redraws the post box when it arrives
    box = page.get_by_placeholder("What's on your mind?").first
    box.fill(text)
    expect(box).to_have_value(text)  # an empty box posts nothing
    page.get_by_role("button", name="Post", exact=True).click()
    buzz.verify_toast("Successfully Saved")
    expect(_card(page, text)).to_be_visible()


@pytest.mark.employee
def test_post_is_seen_liked_and_commented_on_by_a_colleague(hire, sign_in, unique_suffix):
    text = f"Hello {unique_suffix}"
    author, colleague = sign_in(hire(login=True)), sign_in(hire(login=True))
    _post(author, text)

    buzz = BasePage(colleague).go("buzz/viewBuzz")
    card = _card(colleague, text)
    card.locator("#heart-svg").click()
    card.locator("button:has(.bi-chat-text-fill)").click()
    card.get_by_placeholder("Write your comment...").fill(f"Comment {unique_suffix}")
    card.get_by_placeholder("Write your comment...").press("Enter")
    buzz.verify_toast("Successfully Saved")

    author.reload()

    settle(author)
    expect(_card(author, text).get_by_text("1 Like", exact=True)).to_be_visible()
    expect(_card(author, text).get_by_text("1 Comment", exact=True)).to_be_visible()


@pytest.mark.employee
def test_post_can_be_edited_and_deleted_by_its_author(hire, sign_in, unique_suffix):
    page = sign_in(hire(login=True))
    _post(page, f"Draft {unique_suffix}")
    _card(page, f"Draft {unique_suffix}").locator("button:has(.bi-three-dots)").click()
    page.get_by_text("Edit Post").click()
    page.get_by_role("dialog").locator("textarea").fill(f"Final {unique_suffix}")
    page.get_by_role("dialog").get_by_role("button", name="Post").click()
    expect(_card(page, f"Final {unique_suffix}")).to_be_visible()

    _card(page, f"Final {unique_suffix}").locator("button:has(.bi-three-dots)").click()
    page.get_by_text("Delete Post").click()
    BasePage(page).confirm_delete()
    expect(page.get_by_text(f"Final {unique_suffix}")).to_have_count(0)


# --- Maintenance ---

def _enter_maintenance(page: Page, path: str, password: str) -> BasePage:
    """Maintenance asks for the administrator's password again before it opens."""
    form = BasePage(page).go(path)
    page.locator("input[type=password]").fill(password)
    form.click_button("Confirm")
    return form


def test_maintenance_refuses_a_wrong_password(logged_in_page):
    _enter_maintenance(logged_in_page, "maintenance/purgeEmployee", "wrong-password")
    expect(logged_in_page.get_by_text("Invalid credentials")).to_be_visible()
    expect(logged_in_page.get_by_role("heading", name="Administrator Access")).to_be_visible()


def test_former_employee_can_be_purged(logged_in_page, api_admin, mock_data, hire):
    """Purging can't be undone, so it runs only on a temporary employee who has left."""
    person = hire()
    reason = get_json(api_admin, "pim/termination-reasons", limit=1)["data"][0]["id"]
    expect_status(api_admin.post(f"{API}/pim/employees/{person.number}/terminations", data={
        "terminationReasonId": reason, "date": date.today().isoformat(), "note": "purge test"}), 200)
    form = _enter_maintenance(logged_in_page, "maintenance/purgeEmployee",
                              mock_data["users"]["valid_admin"]["password"])
    form.pick_suggestion("Past Employee", person.first)
    form.click_button("Search")
    expect(logged_in_page.get_by_role("button", name="Purge")).to_be_visible()
    settle(logged_in_page)
    shown = logged_in_page.locator("input").evaluate_all("boxes => boxes.map(box => box.value)")
    assert person.first in shown, "a different employee is selected, so nothing was purged"

    with logged_in_page.expect_request(lambda r: r.url.endswith("/maintenance/purge")) as purge:
        form.click_button("Purge")
        logged_in_page.get_by_role("button", name="Yes, Purge").click()

    assert purge.value.post_data_json["empNumber"] == person.number
    form.verify_toast("Success")
    found = get_json(api_admin, "pim/employees", nameOrId=person.first, includeEmployees="currentAndPast")["data"]
    assert found == [], "the name is still stored after purging"


def test_current_employee_cannot_be_purged(logged_in_page, mock_data, hire):
    person = hire()
    form = _enter_maintenance(logged_in_page, "maintenance/purgeEmployee",
                              mock_data["users"]["valid_admin"]["password"])
    form.field("Past Employee").locator("input").press_sequentially(person.first, delay=30)
    expect(logged_in_page.get_by_text("No Records Found")).to_be_visible()


def test_employee_data_can_be_downloaded(logged_in_page, mock_data, hire):
    person = hire()
    form = _enter_maintenance(logged_in_page, "maintenance/accessEmployeeData",
                              mock_data["users"]["valid_admin"]["password"])
    form.pick_suggestion("Employee Name", person.first)
    form.click_button("Search")
    with logged_in_page.expect_download() as download:
        form.click_button("Download")
    with open(download.value.path(), encoding="utf-8") as file:
        assert person.first in file.read()


def test_candidates_of_a_vacancy_can_be_purged(logged_in_page, api_admin, create, mock_data, hire, undo,
                                               unique_suffix):
    """Runs only on a temporary vacancy, because purging can't be undone."""
    title = get_json(api_admin, "admin/job-titles", limit=1)["data"][0]
    vacancy = create("recruitment/vacancies", name=f"Vacancy {unique_suffix}", jobTitleId=title["id"],
                     employeeId=hire().number, numOfPositions=1, description="", status=True, isPublished=False)
    create("recruitment/candidates", firstName=f"Cand{unique_suffix}", middleName="", lastName="Idate",
           email=f"{unique_suffix}@example.com", contactNumber="", vacancyId=vacancy["id"], keywords="",
           comment="", dateOfApplication=date.today().isoformat(), consentToKeepData=False)
    form = _enter_maintenance(logged_in_page, "maintenance/purgeCandidateData",
                              mock_data["users"]["valid_admin"]["password"])
    form.pick_suggestion("Vacancy", vacancy["name"])
    form.click_button("Search")
    expect(form.rows()).to_have_count(1)
    expect(form.rows(f"Cand{unique_suffix}")).to_have_count(1)
    form.click_button("Purge All")
    logged_in_page.get_by_role("button", name="Yes, Purge").click()
    form.verify_toast("Success")
    stored = get_json(api_admin, "recruitment/candidates", vacancyId=vacancy["id"])["data"]
    assert f"Cand{unique_suffix}" not in str(stored), "the name is still stored after purging"
