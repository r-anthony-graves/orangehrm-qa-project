"""The record types OrangeHRM manages with the same list, add, edit and delete screens."""

from __future__ import annotations

from dataclasses import dataclass, field
import random
from datetime import date
from typing import Callable

from pages.base_page import BasePage

Fill = Callable[[BasePage], None]


@dataclass(frozen=True)
class Record:
    """One record type: where its screens are, and what its add form needs besides a name."""

    id: str
    list_url: str
    add_url: str
    api: str
    name_label: str = "Name"
    api_key: str = "name"
    api_params: dict[str, str] = field(default_factory=lambda: {"limit": "0"})
    extra: list[Fill] = field(default_factory=list)
    toast: bool = True  # False: the form moves on to another screen too fast to show one
    other_required: tuple[str, ...] = ()
    unique: bool = True
    unique_field: str | None = None  # the field that must be unique, when it isn't the name


def choose(label: str, option: str | None = None) -> Fill:
    return lambda form: form.select_option(label, option)


def enter(label: str, value: str) -> Fill:
    return lambda form: form.fill_text(label, value)


def date_this_year(label: str) -> Fill:
    """One random date per test run: the holiday list shows only the current year by default.

    Not in June, when other tests count the working days in a leave request.
    """
    day = date(date.today().year, random.choice([1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12]), random.randint(1, 28))
    return lambda form: form.set_date(label, day)


RECORDS: list[Record] = [
    Record("job-title", "admin/viewJobTitleList", "admin/saveJobTitle", "admin/job-titles", "Job Title", "title"),
    Record("job-category", "admin/jobCategory", "admin/saveJobCategory", "admin/job-categories"),
    Record("employment-status", "admin/employmentStatus", "admin/saveEmploymentStatus", "admin/employment-statuses"),
    Record("pay-grade", "admin/viewPayGrades", "admin/payGrade", "admin/pay-grades", toast=False),
    Record("work-shift", "admin/workShift", "admin/saveWorkShifts", "admin/work-shifts", "Shift Name"),
    Record("location", "admin/viewLocations", "admin/saveLocation", "admin/locations",
           extra=[choose("Country", "Canada")], other_required=("Country",)),
    Record("skill", "admin/viewSkills", "admin/saveSkills", "admin/skills"),
    Record("education", "admin/viewEducation", "admin/saveEducation", "admin/educations", "Level"),
    Record("license", "admin/viewLicenses", "admin/saveLicenses", "admin/licenses"),
    Record("language", "admin/viewLanguages", "admin/saveLanguages", "admin/languages"),
    Record("membership", "admin/membership", "admin/saveMemberships", "admin/memberships"),
    Record("nationality", "admin/nationality", "admin/saveNationality", "admin/nationalities"),
    Record("oauth-client", "admin/registerOAuthClient", "admin/saveOAuthClient", "admin/oauth-clients",
           extra=[enter("Redirect URI", "https://example.com/callback")], other_required=("Redirect URI",)),
    Record("login-provider", "admin/openIdProvider", "admin/addAuthProvider", "auth/openid-providers",
           api_key="providerName",
           extra=[enter("Provider URL", "https://example.com"), enter("Client ID", "test-client"),
                  enter("Client Secret", "test-only-secret")],
           other_required=("Provider URL", "Client ID", "Client Secret")),
    Record("termination-reason", "pim/viewTerminationReasons", "pim/saveTerminationReasons",
           "pim/termination-reasons"),
    Record("reporting-method", "pim/viewReportingMethods", "pim/saveReportingMethod", "pim/reporting-methods"),
    Record("custom-field", "pim/listCustomFields", "pim/saveCustomFields", "pim/custom-fields",
           "Field Name", "fieldName",
           extra=[choose("Screen", "Personal Details"), choose("Type", "Text or Number")],
           other_required=("Screen", "Type")),
    Record("leave-type", "leave/leaveTypeList", "leave/defineLeaveType", "leave/leave-types"),
    Record("holiday", "leave/viewHolidayList", "leave/saveHolidays", "leave/holidays",
           # This year only: the API needs a date range, and every test holiday is in this year.
           api_params={"fromDate": f"{date.today().year}-01-01", "toDate": f"{date.today().year}-12-31", "limit": "0"},
           extra=[date_this_year("Date")], other_required=("Date",), unique_field="Date"),
    Record("claim-event", "claim/viewEvents", "claim/saveEvents", "claim/events", "Event Name"),
    Record("expense-type", "claim/viewExpense", "claim/saveExpense", "claim/expenses/types"),
    Record("customer", "time/viewCustomers", "time/addCustomer", "time/customers"),
    Record("kpi", "performance/searchKpi", "performance/saveKpi", "performance/kpis",
           "Key Performance Indicator", "title",
           extra=[choose("Job Title"), enter("Minimum Rating", "1"), enter("Maximum Rating", "5")],
           other_required=("Job Title",), unique=False),
]
