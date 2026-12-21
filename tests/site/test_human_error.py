"""Human error: what OrangeHRM does with the ordinary mistakes busy people make.

Each test asks whether a mistake is prevented, pointed out, or can be undone. Known defects are strict expected
failures that accept only ``KnownDefect``, which a test raises at its last check. A broken step or a failed clean-up
therefore still fails.
"""

from __future__ import annotations

from datetime import date, timedelta
from typing import Any, Callable

import pytest
from playwright.sync_api import Page, expect

from pages.admin_page import AdminPage
from pages.base_page import BasePage
from pages.leave_page import LeavePage
from tests.site.conftest import LEAVE_TYPE, Person, remove
from utils.api_client import API, expect_status, get_json
from utils.settle import settle

pytestmark = [pytest.mark.e2e, pytest.mark.regression]

ADMIN_ROLE = 1


class KnownDefect(Exception):
    """OrangeHRM did the wrong thing this test is about."""


def known_defect(number: int, problem: str) -> pytest.MarkDecorator:
    return pytest.mark.xfail(strict=True, raises=KnownDefect, reason=f"BUG-ORANGEHRM-{number:03}: {problem}")


def php_defect(number: int, problem: str) -> pytest.MarkDecorator:
    """A known defect of PHP OrangeHRM that OrangeHRM-Python doesn't have: expected to fail on PHP only.

    On the Python port the test must pass, so a migration that brought the defect back would fail it.
    """
    return pytest.mark.php_defect(f"BUG-ORANGEHRM-{number:03}: {problem}")


@pytest.fixture(autouse=True)
def _expect_php_defect(request):
    mark = request.node.get_closest_marker("php_defect")
    if mark and request.getfixturevalue("target_app") == "php":
        request.applymarker(pytest.mark.xfail(strict=True, raises=KnownDefect, reason=mark.args[0]))


def monday(year: int) -> date:
    """The first Monday in June, a month with no holidays in the test data."""
    first = date(year, 6, 1)
    return first + timedelta(days=-first.weekday() % 7)


def _employees(api, text: str) -> list[dict[str, Any]]:
    return get_json(api, "pim/employees", nameOrId=text, limit=0)["data"]


def _remove_all(api, path: str, ids: list[int]) -> None:
    if ids:
        remove(api, path, *ids)


@pytest.fixture
def new_name(api_admin, undo, unique_suffix) -> str:
    """A first name for an employee added through a form. Everyone found by it is deleted afterwards."""
    undo.append(lambda: _remove_all(api_admin, "pim/employees", [e["empNumber"] for e in _employees(api_admin, unique_suffix)]))
    return f"Slip{unique_suffix}"


def _add_employee_form(page: Page, first: str, employee_id: str) -> BasePage:
    form = BasePage(page).go("pim/addEmployee")
    expect(form.field("Employee Id").locator("input")).not_to_have_value("")  # wait for the suggested id
    page.get_by_placeholder("First Name").fill(first)
    page.get_by_placeholder("Last Name").fill("Mistake")
    form.fill_text("Employee Id", employee_id)
    return form


def _answer(page: Page) -> None:
    """Wait until OrangeHRM has reacted to a save, with a message or a field error."""
    page.locator(".oxd-toast, .oxd-input-field-error-message").first.wait_for()


# --- 18.1 clicking twice ---
def double_click(page: Page, button: str) -> None:
    """Double-click a button and wait until everything it started has finished.

    If only one click reached the button, the test would prove nothing, so that is an error, not a result.
    """
    clicks: list[str] = []
    page.on("console", lambda message: clicks.append(message.text) if message.text == "button clicked" else None)
    target = page.get_by_role("button", name=button, exact=True).last  # an open dialog's button comes last
    target.evaluate("button => button.addEventListener('click', () => console.log('button clicked'), true)")
    target.dblclick()
    _answer(page)
    settle(page)
    page.wait_for_timeout(1000)  # a second save may still be running after the page has moved on
    if len(clicks) != 2:
        raise RuntimeError(f"{len(clicks)} of 2 clicks reached the {button} button")


def _twice_employee(get: Callable[[str], Any]) -> int:
    page, name = get("logged_in_page"), get("new_name")
    _add_employee_form(page, name, employee_id="")
    double_click(page, "Save")
    return len(_employees(get("api_admin"), name))


def _twice_candidate(get: Callable[[str], Any]) -> int:
    page, api, name = get("logged_in_page"), get("api_admin"), f"Double{get('unique_suffix')}"

    def found() -> list[int]:
        return [c["id"] for c in get_json(api, "recruitment/candidates", limit=0)["data"] if c["firstName"] == name]

    get("undo").append(lambda: _remove_all(api, "recruitment/candidates", found()))
    form = BasePage(page).go("recruitment/addCandidate")
    page.get_by_placeholder("First Name").fill(name)
    page.get_by_placeholder("Last Name").fill("Mistake")
    form.fill_text("Email", f"{name}@example.com")
    double_click(page, "Save")
    return len(found())


def _claim_form(page: Page, event: str) -> BasePage:
    claim = BasePage(page).go("claim/submitClaim")
    claim.select_option("Event", event)
    claim.select_option("Currency", "Canadian Dollar")
    return claim


def _expense_form(page: Page, event: str, expense: str, amount: str) -> BasePage:
    """A new claim with its first expense typed in but not saved."""
    claim = _claim_form(page, event)
    claim.click_button("Create")
    page.wait_for_url("**/claim/submitClaim/id/*")
    settle(page)
    page.get_by_role("button", name="Add").first.click()
    claim.select_option("Expense Type", expense)
    claim.set_date("Date", date.today())
    claim.fill_text("Amount", amount)
    return claim


def _twice_claim(get: Callable[[str], Any]) -> int:
    page, (event, _) = get("sign_in")(get("hire")(login=True)), get("claim_types")
    _claim_form(page, event)
    double_click(page, "Create")
    claims = BasePage(page).go("claim/viewClaim")
    expect(claims.rows(event).first).to_be_visible()
    return claims.rows(event).count()


def _twice_expense(get: Callable[[str], Any]) -> int:
    page, (event, expense) = get("sign_in")(get("hire")(login=True)), get("claim_types")
    claim = _expense_form(page, event, expense, "12.50")
    double_click(page, "Save")
    page.reload()
    settle(page)
    expect(claim.rows(expense).first).to_be_visible()
    return claim.rows(expense).count()


@known_defect(6, "double-clicking Save creates the record twice")
@pytest.mark.parametrize("save_twice", [
    pytest.param(_twice_employee, id="employee-without-id", marks=pytest.mark.admin_tasks),
    pytest.param(_twice_candidate, id="candidate", marks=pytest.mark.admin_tasks),
    pytest.param(_twice_claim, id="claim", marks=pytest.mark.employee),
    pytest.param(_twice_expense, id="expense", marks=pytest.mark.employee),
])
def test_double_click_adds_one_record(request, save_twice):
    saved = save_twice(request.getfixturevalue)
    assert saved, "nothing was saved, so this says nothing about duplicates"
    if saved > 1:
        raise KnownDefect(f"one double-click saved {saved} records")


def test_double_click_adds_one_employee_with_an_id(logged_in_page, api_admin, new_name, unique_suffix):
    """The employee id must be unique, so the second save is refused."""
    _add_employee_form(logged_in_page, new_name, employee_id=unique_suffix)
    double_click(logged_in_page, "Save")
    assert len(_employees(api_admin, new_name)) == 1


@pytest.mark.employee
def test_double_click_books_leave_once(hire, sign_in, entitle):
    employee = hire(login=True)
    entitle(employee)
    form = _leave_form(sign_in(employee), monday(date.today().year))
    double_click(form.page, "Apply")
    # Each click first asks whether the dates overlap. If the second click's answer comes back before the first
    # booking is saved, the second booking is sent and refused (a message pops up); if after, the form shows the
    # overlapping request instead and sends nothing. Either way the second click is caught.
    refused = form.page.locator(".oxd-toast").filter(has_text="Overlapping Leave Request Found")
    shown = form.page.get_by_text("Overlapping Leave Request(s) Found")
    expect(refused.or_(shown).first).to_be_visible()
    expect(_my_leave(form.page)).to_have_count(1)


# --- 18.2 typing slips ---
HOURS_ERROR = "Should Be Less Than 24 and in HH:MM or Decimal Format"


@pytest.mark.employee
@pytest.mark.parametrize("hours, allowed", [("23:59", True), ("24:00", False), ("80", False), ("-8", False), ("8:75", False)],
                         ids=["just-under-a-day", "a-full-day", "80-instead-of-8", "negative", "75-minutes"])
def test_timesheet_hours_limits(hire, sign_in, hours, allowed):
    page = sign_in(hire(login=True))
    BasePage(page).go("time/viewMyTimesheet").click_button("Edit")
    page.wait_for_url("**/time/editTimesheet/*")
    page.locator("table input").nth(1).fill("99")  # show the message first, so its absence means something
    expect(page.get_by_text(HOURS_ERROR)).to_be_visible()
    page.locator("table input").nth(1).fill(hours)
    page.wait_for_timeout(500)  # the form checks shortly after typing stops
    expect(page.get_by_text(HOURS_ERROR)).to_be_visible(visible=not allowed)


@pytest.mark.employee
@pytest.mark.parametrize("amount, message", [
    ("0", "Invalid Parameter"), ("-5", "Should be a valid number"), ("1.999", "Should be a valid number"),
    ("10000000000", "Should be less than 10,000,000,000"),
], ids=["zero", "negative", "three-decimals", "extra-zeros"])
def test_expense_amount_limits(hire, sign_in, claim_types, amount, message):
    page = sign_in(hire(login=True))
    claim = _expense_form(page, *claim_types, amount)
    page.get_by_role("dialog").get_by_role("button", name="Save").click()
    expect(page.get_by_text(message).first).to_be_visible()
    page.reload()
    settle(page)
    claim.verify_no_records()


@known_defect(10, "a birth date in the future is accepted")
def test_birth_date_in_the_future_is_refused(logged_in_page, api_admin, hire):
    number = hire().number
    later = date.today() + timedelta(days=365)
    form = BasePage(logged_in_page).go(f"pim/viewPersonalDetails/empNumber/{number}")
    expect(logged_in_page.get_by_placeholder("Last Name")).not_to_have_value("")
    form.set_date("Date of Birth", later)
    form.click_button("Save")
    _answer(logged_in_page)
    stored = get_json(api_admin, f"pim/employees/{number}/personal-details")["data"]["birthday"]
    if stored == later.isoformat():
        raise KnownDefect("a birth date one year ahead was saved")
    assert stored is None


def test_entitlement_over_the_limit_is_refused(logged_in_page):
    form = BasePage(logged_in_page).go("leave/addLeaveEntitlement")
    form.fill_text("Entitlement", "10000")
    expect(form.field_error("Entitlement")).to_have_text("Should be less than 10000")


def test_entitlement_cannot_drop_below_the_days_used(logged_in_page, api_admin, api_for, hire, entitle):
    employee = hire(login=True)
    entitle(employee, 5)
    first = monday(date.today().year)
    entitlement = get_json(api_admin, "leave/leave-entitlements", empNumber=employee.number)["data"][0]
    expect_status(api_for(employee).post(f"{API}/leave/leave-requests", data={
        "leaveTypeId": entitlement["leaveType"]["id"], "fromDate": first.isoformat(),
        "toDate": (first + timedelta(days=3)).isoformat(), "comment": None}), 200)

    form = BasePage(logged_in_page).go("leave/viewLeaveEntitlements")
    form.pick_suggestion("Employee Name", employee.first)
    form.click_button("Search")
    form.edit_row(LEAVE_TYPE)
    form.fill_text("Entitlement", "2")
    form.click_button("Save")
    expect(form.field_error("Entitlement")).to_have_text("Used amount exceeds the current amount")
    assert get_json(api_admin, "leave/leave-entitlements", empNumber=employee.number)["data"][0]["entitlement"] == 5


# --- 18.3 messy text ---
@pytest.mark.parametrize("name", ["Zoë", "O'Brien", "李"], ids=["accent", "apostrophe", "chinese"])
def test_names_from_any_language_are_kept(logged_in_page, new_name, unique_suffix, name):
    _add_employee_form(logged_in_page, f"{name}{unique_suffix}", unique_suffix).save()
    logged_in_page.wait_for_url("**/pim/viewPersonalDetails/empNumber/*")
    logged_in_page.reload()
    settle(logged_in_page)
    expect(logged_in_page.get_by_placeholder("First Name")).to_have_value(f"{name}{unique_suffix}")


def test_html_in_a_name_is_shown_as_text(logged_in_page, new_name, unique_suffix):
    _add_employee_form(logged_in_page, f"<b>{unique_suffix}</b>", unique_suffix).save()
    logged_in_page.wait_for_url("**/pim/viewPersonalDetails/empNumber/*")
    listing = BasePage(logged_in_page).go("pim/viewEmployeeList")
    listing.fill_text("Employee Id", unique_suffix)
    listing.click_button("Search")
    expect(listing.rows(f"<b>{unique_suffix}</b>")).to_have_count(1)
    expect(logged_in_page.locator("b", has_text=unique_suffix)).to_have_count(0)


@php_defect(9, "an emoji in a name causes a server error")
def test_emoji_in_a_name_is_handled(logged_in_page, new_name, unique_suffix):
    """Saving it or refusing it with a clear message are both fine. An unexpected error isn't."""
    _add_employee_form(logged_in_page, f"{new_name}😀", unique_suffix).click_button("Save")
    _answer(logged_in_page)
    if logged_in_page.get_by_text("Unexpected Error Occurred").count():
        raise KnownDefect("the server failed instead of saving the name or refusing it")


@pytest.mark.admin_tasks
def test_space_before_a_username_is_removed(logged_in_page, hire, sign_in, unique_suffix):
    person, username, password = hire(), f"space.{unique_suffix}", f"Temp-{unique_suffix}-Pw1!"
    form = AdminPage(logged_in_page)
    form.open_add_user()
    form.select_option("User Role", "ESS")
    form.select_option("Status", "Enabled")
    form.pick_employee(person.first, person.last)
    form.fill_text("Username", f" {username}")
    form.fill_text("Password", password)
    form.fill_text("Confirm Password", password)
    form.save()
    sign_in(Person(person.number, person.first, person.last, username, password))


# --- 18.4 asking for too much leave ---
def _leave_form(page: Page, start: date, end: date | None = None) -> LeavePage:
    """The leave form, filled in but not sent."""
    form = LeavePage(page)
    page.goto(form.APPLY_URL)
    settle(page)
    form.select_option("Leave Type", LEAVE_TYPE)
    form.set_date("From Date", start)
    form.set_date("To Date", end or start)
    return form


def _my_leave(page: Page):
    """Everything in the signed-in person's leave list, which starts with this year's leave in any status."""
    leave = LeavePage(page)
    leave.open_my_leave()
    return leave.rows()


@pytest.fixture
def on_leave(hire, sign_in, entitle) -> Callable[[int], tuple[Person, Page]]:
    """Sign in as a new employee with this many days of leave left this year."""
    def _on_leave(days: int) -> tuple[Person, Page]:
        employee = hire(login=True)
        entitle(employee, days)
        return employee, sign_in(employee)

    return _on_leave


def _apply(page: Page, answer: str, start: date, end: date | None = None, half: str | None = None) -> None:
    """Send a leave request and check the answer."""
    form = _leave_form(page, start, end)
    if half:
        form.select_option("Duration", half)
    form.save("Apply", toast=answer)


ACCEPTED, TOO_MUCH = "Successfully Saved", "Leave Balance Exceeded"


@pytest.mark.employee
def test_leave_balance_is_the_limit(on_leave):
    _, page = on_leave(2)
    start = monday(date.today().year)
    _apply(page, TOO_MUCH, start, start + timedelta(days=2))
    _apply(page, ACCEPTED, start, start + timedelta(days=1))
    _apply(page, TOO_MUCH, start + timedelta(days=7))
    expect(_my_leave(page)).to_have_count(1)


@pytest.mark.employee
def test_weekends_do_not_use_leave(on_leave):
    _, page = on_leave(10)  # the list also shows the balance, which must not be 2.00 whatever is counted
    friday = monday(date.today().year) + timedelta(days=4)
    _apply(page, ACCEPTED, friday, friday + timedelta(days=3))
    expect(_my_leave(page)).to_contain_text("2.00")


@pytest.mark.employee
def test_weekend_only_leave_is_refused(on_leave):
    _, page = on_leave(5)
    saturday = monday(date.today().year) + timedelta(days=5)
    _apply(page, "No Working Days Selected", saturday, saturday + timedelta(days=1))


@pytest.mark.employee
def test_holidays_do_not_use_leave(on_leave, create, unique_suffix):
    """The holiday is in September, so it can't change the June leave of tests running at the same time."""
    _, page = on_leave(10)  # the list also shows the balance, which must not be 2.00 whatever is counted
    wednesday = date(date.today().year, 9, 8)
    wednesday += timedelta(days=(2 - wednesday.weekday()) % 7)
    create("leave/holidays", name=f"Holiday {unique_suffix}", date=wednesday.isoformat(), recurring=False, length=0)
    around = wednesday - timedelta(days=1), wednesday + timedelta(days=1)
    _apply(page, ACCEPTED, *around)
    expect(_my_leave(page)).to_contain_text("2.00")


@pytest.mark.employee
def test_two_half_days_make_one_day(on_leave):
    _, page = on_leave(1)
    day = monday(date.today().year)
    _apply(page, ACCEPTED, day, half="Half Day - Morning")
    _leave_form(page, day).select_option("Duration", "Half Day - Morning")
    LeavePage(page).click_button("Apply")
    expect(page.get_by_text("Overlapping Leave Request(s) Found")).to_be_visible()
    _apply(page, ACCEPTED, day, half="Half Day - Afternoon")
    _apply(page, TOO_MUCH, day + timedelta(days=1))
    expect(_my_leave(page)).to_have_count(2)


@pytest.mark.employee
def test_leave_across_the_year_end_needs_both_years(on_leave, entitle):
    employee, page = on_leave(5)
    year = date.today().year
    _apply(page, TOO_MUCH, date(year, 12, 28), date(year + 1, 1, 8))
    entitle(employee, 10, year + 1)
    _apply(page, ACCEPTED, date(year, 12, 28), date(year + 1, 1, 8))


# --- 18.5 leaving partway ---
@pytest.mark.parametrize("leave", ["refresh", "back", "cancel"])
def test_half_filled_form_saves_nothing(logged_in_page, api_admin, new_name, unique_suffix, leave):
    BasePage(logged_in_page).go("pim/viewEmployeeList")
    _add_employee_form(logged_in_page, new_name, unique_suffix)
    if leave == "refresh":
        logged_in_page.reload()
    elif leave == "back":
        logged_in_page.go_back()
    else:
        logged_in_page.get_by_role("button", name="Cancel").click()
    logged_in_page.wait_for_url("**/pim/addEmployee" if leave == "refresh" else "**/pim/viewEmployeeList")
    settle(logged_in_page)
    assert _employees(api_admin, new_name) == []


# --- 18.6 working from an old screen ---
@pytest.mark.supervisor
def test_cancelled_leave_cannot_be_approved_from_an_old_screen(hire, sign_in, entitle, unique_suffix):
    boss = hire(login=True)
    employee = hire(login=True, supervisor=boss)
    entitle(employee)
    day = monday(date.today().year)
    own = LeavePage(sign_in(employee))
    own.apply_for_leave(LEAVE_TYPE, day, unique_suffix)

    old = LeavePage(sign_in(boss))
    old.open_leave_list()
    old.filter_by_date(day)
    expect(old.request_row(unique_suffix)).to_be_visible()
    _my_leave(own.page).get_by_role("button", name="Cancel").click()
    own.verify_toast("Successfully Updated")

    old.request_row(unique_suffix).get_by_role("button", name="Approve").click()
    old.verify_toast("Performed action not allowed")
    expect(_my_leave(own.page)).to_contain_text("Cancelled")


@known_defect(7, "saving from an old screen erases another person's change")
@pytest.mark.admin_tasks
def test_saving_from_an_old_screen_keeps_the_other_change(logged_in_page, api_admin, hire, sign_in):
    employee = hire(login=True)
    old, own = logged_in_page, sign_in(employee)
    for page, path in ((old, f"pim/viewPersonalDetails/empNumber/{employee.number}"), (own, "pim/viewMyDetails")):
        BasePage(page).go(path)
        expect(page.get_by_placeholder("Last Name")).to_have_value(employee.last)

    own.get_by_placeholder("Middle Name").fill("Newname")
    BasePage(own).save()
    BasePage(old).fill_text("Driver's License Number", "X123")
    BasePage(old).click_button("Save")
    _answer(old)

    stored = get_json(api_admin, f"pim/employees/{employee.number}/personal-details")["data"]
    assert stored["drivingLicenseNo"] == "X123"
    if stored["middleName"] != "Newname":
        raise KnownDefect("the employee's own change was erased")


@pytest.mark.employee
def test_disabled_account_is_signed_out(logged_in_page, hire, sign_in):
    person = hire(login=True)
    page = sign_in(person)
    users = AdminPage(logged_in_page)
    users.open_users()
    users.search_username(person.username)
    expect(users.rows()).to_have_count(1)
    users.edit_row(person.username)
    users.select_option("Status", "Disabled")
    users.save()

    page.goto("/web/index.php/pim/viewMyDetails")
    page.wait_for_url("**/auth/login")


# --- 18.7 the wrong person or button ---
def _supervisor_options(page: Page, employee: Person, typed: str):
    """What the form offers when this text is typed as the employee's supervisor."""
    form = BasePage(page).go(f"pim/viewReportToDetails/empNumber/{employee.number}")
    page.get_by_role("button", name="Add").first.click()
    with page.expect_response(lambda r: "/api/v2/pim/employees" in r.url and typed in r.url):
        form.field("Name").locator("input").press_sequentially(typed, delay=30)
    return page.get_by_role("option")


def test_nobody_can_be_their_own_supervisor(logged_in_page, hire):
    person = hire()
    expect(_supervisor_options(logged_in_page, person, person.first)).to_have_text("No Records Found")


def test_supervisors_cannot_form_a_circle(logged_in_page, hire):
    boss, stranger = hire(), hire()
    report = hire(supervisor=boss)
    expect(_supervisor_options(logged_in_page, boss, stranger.first)).to_contain_text(stranger.name)
    expect(_supervisor_options(logged_in_page, boss, report.first)).to_have_text("No Records Found")


@pytest.mark.admin_tasks
def test_own_account_cannot_be_deleted(api_admin, hire, sign_in, unique_suffix):
    admin = hire()
    admin = Person(admin.number, admin.first, admin.last, f"admin.{unique_suffix}", f"Temp-{unique_suffix}-Pw1!")
    expect_status(api_admin.post(f"{API}/admin/users", data={
        "username": admin.username, "password": admin.password, "status": True, "userRoleId": ADMIN_ROLE,
        "empNumber": admin.number}), 200)
    users = AdminPage(sign_in(admin))
    users.open_users()
    users.search_username(admin.username)
    expect(users.rows()).to_have_count(1)
    users.click_row_icon(admin.username, "bi-trash")
    users.verify_toast("Cannot be deleted")
    sign_in(admin)


def test_deleted_job_title_stays_on_the_employee(logged_in_page, api_admin, hire, create, unique_suffix):
    title, person = create("admin/job-titles", title=f"Job {unique_suffix}", description="", note=""), hire()
    expect_status(api_admin.put(f"{API}/pim/employees/{person.number}/job-details", data={"jobTitleId": title["id"]}), 200)
    titles = BasePage(logged_in_page).go("admin/viewJobTitleList")
    titles.click_row_icon(title["title"], "bi-trash")
    titles.confirm_delete()
    job = BasePage(logged_in_page).go(f"pim/viewJobDetails/empNumber/{person.number}")
    expect(job.field("Job Title")).to_contain_text(title["title"])


# --- 18.8 the wrong file ---
@pytest.fixture
def csv_columns(api_admin) -> list[str]:
    """The columns OrangeHRM expects, from the sample file it offers for download."""
    return api_admin.get("/web/index.php/pim/sampleCsvDownload").text().splitlines()[0].split(",")


def csv_row(columns: list[str], **values: str) -> str:
    unknown = values.keys() - set(columns)
    if unknown:
        raise RuntimeError(f"OrangeHRM's sample file has no column {unknown}")
    return ",".join(values.get(column, "") for column in columns)


def import_file(page: Page, *lines: str) -> str:
    """Import a CSV file and return what OrangeHRM says about it."""
    BasePage(page).go("pim/pimCsvImport")
    page.locator("input[type=file]").set_input_files(
        {"name": "people.csv", "mimeType": "text/csv", "buffer": "\n".join((*lines, "")).encode()})
    page.get_by_role("button", name="Upload").click()
    answer = page.get_by_role("dialog").or_(page.locator(".oxd-toast")).first
    answer.wait_for()
    return answer.inner_text()


def test_import_names_the_failing_row(logged_in_page, api_admin, csv_columns, new_name):
    said = import_file(logged_in_page, ",".join(csv_columns), csv_row(csv_columns, first_name=new_name, last_name="Good"),
                       csv_row(csv_columns, first_name=f"{new_name}b"))  # no last name
    assert "1 Record Successfully Imported" in said and "1 Record Failed to Import" in said
    assert said.split("Failed Rows")[1].split()[0] == "3"
    assert [e["lastName"] for e in _employees(api_admin, new_name)] == ["Good"]


def test_import_refuses_the_same_person_twice(logged_in_page, api_admin, csv_columns, new_name, unique_suffix):
    row = csv_row(csv_columns, first_name=new_name, last_name="Mistake", employee_id=unique_suffix)
    said = import_file(logged_in_page, ",".join(csv_columns), row, row)
    assert "1 Record Failed to Import" in said
    assert len(_employees(api_admin, new_name)) == 1


def test_import_refuses_a_missing_column(logged_in_page, api_admin, csv_columns, new_name):
    short = csv_columns[:-1]
    said = import_file(logged_in_page, ",".join(short), csv_row(short, first_name=new_name, last_name="Mistake"))
    assert "The CSV File Is Not Valid" in said
    assert _employees(api_admin, new_name) == []


@known_defect(8, "an import drops values it can't read and reports success")
@pytest.mark.parametrize("column, value", [("date_of_birth", "2026-13-45"), ("gender", "Femail")],
                         ids=["impossible-birth-date", "misspelled-gender"])
def test_import_reports_values_it_cannot_read(logged_in_page, api_admin, csv_columns, new_name, column, value):
    said = import_file(logged_in_page, ",".join(csv_columns),
                       csv_row(csv_columns, first_name=new_name, last_name="Mistake", **{column: value}))
    if "Failed" in said:
        return  # reported, as it should be
    assert "1 Record Successfully Imported" in said
    number = _employees(api_admin, new_name)[0]["empNumber"]
    stored = get_json(api_admin, f"pim/employees/{number}/personal-details")["data"]
    assert stored["birthday"] is None and stored["gender"] is None
    raise KnownDefect(f"{value} was left out, and the import only said: {said!r}")
