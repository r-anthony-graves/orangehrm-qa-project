"""PIM employee profile: every tab saves, shows, edits and deletes its own records."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Callable

import pytest
from playwright.sync_api import expect

from pages.base_page import BasePage
from utils.api_client import get_json

pytestmark = [pytest.mark.e2e, pytest.mark.regression]

PICTURE = Path(__file__).resolve().parents[2] / "docs" / "knowledge-base" / "images"
Fill = Callable[[BasePage, str], None]


@dataclass(frozen=True)
class Section:
    """One table on an employee's profile. ``text`` is the unique value the test types or selects."""

    id: str
    tab: str
    fill: Fill
    change: Fill
    changed_text: str
    add_button: int = 0
    lookup: str | None = None  # record type that must exist before it can be chosen here
    can_delete: bool = True


def _salary(form: BasePage, text: str) -> None:
    form.fill_text("Salary Component", text)
    form.select_option("Currency", "Canadian Dollar")
    form.fill_text("Amount", "50000")


def _work(form: BasePage, text: str) -> None:
    form.fill_text("Company", text)
    form.fill_text("Job Title", "Tester")


def _dependent(form: BasePage, text: str) -> None:
    form.fill_text("Name", text)
    form.select_option("Relationship", "Child")


def _emergency(form: BasePage, text: str) -> None:
    form.fill_text("Name", text)
    form.fill_text("Relationship", "Friend")
    form.fill_text("Mobile", "5550100")


def _language(form: BasePage, text: str) -> None:
    form.select_option("Language", text)
    form.select_option("Fluency", "Reading")
    form.select_option("Competency", "Good")


def _membership(form: BasePage, text: str) -> None:
    form.select_option("Membership", text)
    form.fill_text("Subscription Amount", "25")  # left blank, the record can't be edited: BUG-ORANGEHRM-004


SECTIONS = [
    Section("emergency-contact", "viewEmergencyContacts", _emergency,
            lambda f, t: f.fill_text("Mobile", "5550199"), "5550199"),
    Section("dependent", "viewDependents", _dependent,
            lambda f, t: f.set_date("Date of Birth", date(2015, 5, 20)), "2015-05-20"),
    Section("immigration", "viewImmigration", lambda f, t: f.fill_text("Number", t),
            lambda f, t: f.set_date("Expiry Date", date(2031, 1, 15)), "2031-01-15"),
    Section("salary", "viewSalaryList", _salary, lambda f, t: f.fill_text("Amount", "60000"), "60000"),
    Section("membership", "viewMemberships", _membership,
            lambda f, t: f.select_option("Subscription Paid By", "Company"), "Company", lookup="admin/memberships"),
    Section("work-experience", "viewQualifications", _work,
            lambda f, t: f.fill_text("Job Title", "Lead"), "Lead", 0),
    Section("education", "viewQualifications", lambda f, t: f.select_option("Level", t),
            lambda f, t: f.fill_text("Year", "2019"), "2019", 1, "admin/educations",
            can_delete=False),
    Section("skill", "viewQualifications", lambda f, t: f.select_option("Skill", t),
            lambda f, t: f.fill_text("Years of Experience", "7"), "7", 2, "admin/skills"),
    Section("language", "viewQualifications", _language,
            lambda f, t: f.select_option("Competency", "Mother Tongue"), "Mother Tongue", 3, "admin/languages"),
    Section("license", "viewQualifications", lambda f, t: f.select_option("License Type", t),
            lambda f, t: f.set_date("Expiry Date", date(2030, 6, 30)), "2030-06-30", 4, "admin/licenses"),
]


@pytest.mark.parametrize("section", SECTIONS, ids=lambda s: s.id)
def test_profile_record_can_be_added_edited_and_deleted(logged_in_page, hire, create, unique_suffix, section):
    text = f"E2e {unique_suffix}"
    if section.lookup:
        create(section.lookup, name=text)
    person = hire()
    profile = BasePage(logged_in_page).go(f"pim/{section.tab}/empNumber/{person.number}")

    logged_in_page.get_by_role("button", name="Add").nth(section.add_button).click()
    section.fill(profile, text)
    profile.save()
    expect(profile.rows(text)).to_have_count(1)

    profile.edit_row(text)
    section.change(profile, text)
    profile.save()
    profile.go(f"pim/{section.tab}/empNumber/{person.number}")
    expect(profile.rows(text)).to_contain_text(section.changed_text)
    if not section.can_delete:
        return  # covered by test_education_can_be_deleted

    profile.click_row_icon(text, "bi-trash")
    profile.confirm_delete()
    expect(profile.rows(text)).to_have_count(0)


@pytest.mark.xfail(strict=True, reason="BUG-ORANGEHRM-003: deleting an education record returns 404")
def test_education_can_be_deleted(logged_in_page, hire, create, unique_suffix):
    text = f"E2e {unique_suffix}"
    create("admin/educations", name=text)
    profile = BasePage(logged_in_page).go(f"pim/viewQualifications/empNumber/{hire().number}")
    logged_in_page.get_by_role("button", name="Add").nth(1).click()
    profile.select_option("Level", text)
    profile.save()
    expect(profile.rows(text)).to_have_count(1)

    profile.click_row_icon(text, "bi-trash")
    with logged_in_page.expect_response(lambda r: r.request.method == "DELETE") as deleted:
        logged_in_page.get_by_role("button", name="Yes, Delete").click()

    assert deleted.value.status == 200


@pytest.mark.xfail(strict=True, reason="BUG-ORANGEHRM-004: a membership without an amount can't be edited")
def test_membership_without_an_amount_can_be_edited(logged_in_page, hire, create, unique_suffix):
    text = f"E2e {unique_suffix}"
    create("admin/memberships", name=text)
    profile = BasePage(logged_in_page).go(f"pim/viewMemberships/empNumber/{hire().number}")
    logged_in_page.get_by_role("button", name="Add").first.click()
    profile.select_option("Membership", text)
    profile.save()
    expect(profile.rows(text)).to_have_count(1)

    profile.edit_row(text)

    expect(profile.field("Subscription Amount")).to_be_visible()
    expect(profile.field_error("Subscription Amount")).to_have_count(0)


REQUIRED = [
    ("viewEmergencyContacts", 0, ["Name", "Relationship"]),
    ("viewDependents", 0, ["Name", "Relationship"]),
    ("viewImmigration", 0, ["Number"]),
    ("viewSalaryList", 0, ["Salary Component", "Currency", "Amount"]),
    ("viewMemberships", 0, ["Membership"]),
    ("viewQualifications", 0, ["Company", "Job Title"]),
    ("viewQualifications", 1, ["Level"]),
    ("viewQualifications", 2, ["Skill"]),
    ("viewQualifications", 3, ["Language", "Fluency", "Competency"]),
    ("viewQualifications", 4, ["License Type"]),
    ("viewReportToDetails", 0, ["Name", "Reporting Method"]),
]


@pytest.mark.parametrize("tab, button, labels", REQUIRED, ids=lambda v: "-".join(v) if isinstance(v, list) else str(v))
def test_profile_record_required_fields(logged_in_page, hire, tab, button, labels):
    profile = BasePage(logged_in_page).go(f"pim/{tab}/empNumber/{hire().number}")
    logged_in_page.get_by_role("button", name="Add").nth(button).click()

    profile.click_button("Save")

    for label in labels:
        expect(profile.field_error(label)).to_have_text("Required")


def test_contact_details_are_saved(logged_in_page, hire, unique_suffix):
    number = hire().number
    path = f"pim/contactDetails/empNumber/{number}"
    form = BasePage(logged_in_page).go(path, data=f"pim/employee/{number}/contact-details")
    form.fill_text("City", "Toronto")
    form.select_option("Country", "Canada")
    form.fill_text("Work Email", f"{unique_suffix}@example.com")
    form.save()

    form.go(path)
    expect(form.field("City").locator("input")).to_have_value("Toronto")
    expect(form.field("Country")).to_contain_text("Canada")
    expect(form.field("Work Email").locator("input")).to_have_value(f"{unique_suffix}@example.com")


def test_contact_details_reject_bad_values(logged_in_page, hire):
    number = hire().number
    form = BasePage(logged_in_page).go(f"pim/contactDetails/empNumber/{number}",
                                       data=f"pim/employee/{number}/contact-details")

    form.fill_text("Work Email", "not-an-email")
    form.fill_text("Mobile", "letters")

    expect(form.field_error("Work Email")).to_contain_text("Expected format")
    expect(form.field_error("Mobile")).to_contain_text("Allows numbers")


def test_job_details_are_saved(logged_in_page, api_admin, hire):
    person = hire()
    title = get_json(api_admin, "admin/job-titles", limit=1)["data"][0]["title"]
    path = f"pim/viewJobDetails/empNumber/{person.number}"
    form = BasePage(logged_in_page).go(path, data=f"pim/employees/{person.number}/job-details")
    form.set_date("Joined Date", date(2024, 2, 5))
    form.select_option("Job Title", title)
    form.save()

    form.go(path)
    expect(form.field("Joined Date").locator("input")).to_have_value("2024-02-05")
    expect(form.field("Job Title")).to_contain_text(title)


def test_employee_can_be_terminated_and_reactivated(logged_in_page, hire):
    person = hire()
    form = BasePage(logged_in_page).go(f"pim/viewJobDetails/empNumber/{person.number}")
    logged_in_page.get_by_role("button", name="Terminate Employment").click()
    form.set_date("Termination Date", date.today())
    form.select_option("Termination Reason")
    logged_in_page.get_by_role("dialog").get_by_role("button", name="Save").click()
    form.verify_toast("Successfully")

    listing = BasePage(logged_in_page).go("pim/viewEmployeeList")
    listing.fill_text("Employee Name", person.first)
    listing.click_button("Search")
    listing.verify_no_records()  # past employees are hidden by default
    listing.select_option("Include", "Past Employees Only")
    listing.click_button("Search")
    expect(listing.rows(person.first)).to_have_count(1)

    form.go(f"pim/viewJobDetails/empNumber/{person.number}")
    with logged_in_page.expect_event("load"):  # activating reloads the whole page, which is slow under load
        logged_in_page.get_by_role("button", name="Activate Employment").click()
    expect(logged_in_page.get_by_role("button", name="Terminate Employment")).to_be_visible()


def test_supervisor_can_be_assigned_and_removed(logged_in_page, hire):
    person, boss = hire(), hire()
    profile = BasePage(logged_in_page).go(f"pim/viewReportToDetails/empNumber/{person.number}")
    logged_in_page.get_by_role("button", name="Add").nth(0).click()
    profile.pick_suggestion("Name", boss.first)
    profile.select_option("Reporting Method", "Direct")
    profile.save()
    expect(profile.rows(boss.first)).to_contain_text("Direct")

    # The other side of the relationship: the supervisor now lists this employee.
    other = BasePage(logged_in_page).go(f"pim/viewReportToDetails/empNumber/{boss.number}")
    expect(other.rows(person.first)).to_have_count(1)

    profile.go(f"pim/viewReportToDetails/empNumber/{person.number}")
    profile.click_row_icon(boss.first, "bi-trash")
    profile.confirm_delete()
    expect(profile.rows(boss.first)).to_have_count(0)


def test_attachment_can_be_uploaded_downloaded_and_deleted(logged_in_page, hire, tmp_path, unique_suffix):
    file = tmp_path / f"note-{unique_suffix}.txt"
    file.write_text("attached by an automated test", encoding="utf-8")
    profile = BasePage(logged_in_page).go(f"pim/viewPersonalDetails/empNumber/{hire().number}")
    logged_in_page.get_by_role("button", name="Add").last.click()
    logged_in_page.locator("input[type=file]").set_input_files(file)
    logged_in_page.get_by_role("button", name="Save").last.click()
    profile.verify_toast("Successfully Saved")

    with logged_in_page.expect_download() as download:
        profile.click_row_icon(file.name, "bi-download")
    assert Path(download.value.path()).read_text(encoding="utf-8") == "attached by an automated test"

    profile.click_row_icon(file.name, "bi-trash")
    profile.confirm_delete()
    expect(profile.rows(file.name)).to_have_count(0)


def test_profile_picture_can_be_changed(logged_in_page, api_admin, hire):
    person = hire()
    picture = min(PICTURE.glob("*.png"), key=lambda p: p.stat().st_size)
    form = BasePage(logged_in_page).go(f"pim/viewPhotograph/empNumber/{person.number}")
    logged_in_page.locator("input[type=file]").set_input_files(picture)
    form.save()

    stored = api_admin.get(f"/web/index.php/pim/viewPhoto/empNumber/{person.number}")
    assert stored.body() == picture.read_bytes(), "the stored picture isn't the uploaded file"


def test_profile_picture_rejects_other_file_types(logged_in_page, hire, tmp_path):
    file = tmp_path / "not-a-picture.txt"
    file.write_text("text", encoding="utf-8")
    BasePage(logged_in_page).go(f"pim/viewPhotograph/empNumber/{hire().number}")

    logged_in_page.locator("input[type=file]").set_input_files(file)

    expect(logged_in_page.get_by_text("File type not allowed")).to_be_visible()
