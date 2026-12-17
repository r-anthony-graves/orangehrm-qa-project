"""Plain-English labels for a parametrized test's variations, such as "Employee: user accounts, refused"."""

from __future__ import annotations

import re

from tests.site.screens import SCREENS

ROLES = {"admin": "Admin", "ess1": "Employee", "supervisor": "Supervisor", "projectadmin": "Project admin",
         "hiringmanager": "Hiring manager", "interviewer": "Interviewer", "reviewer": "Reviewer"}
DATA = {"admin/users": "user accounts", "performance/manage/reviews": "managing reviews",
        "recruitment/vacancies": "vacancies", "recruitment/candidates": "candidates",
        "performance/employees/reviews": "employee reviews"}
QUALIFICATIONS = ("Work experience", "Education", "Skill", "Language", "License")
EXACT = {
    "admin/listMailConfiguration-labels0": "Email settings", "admin/saveSystemUser-labels1": "Add user",
    "claim/submitClaim-labels0": "Submit a claim", "claim/assignClaim-labels1": "Assign a claim",
    "leave/defineWorkWeek": "Work week", "leave/defineLeavePeriod": "Leave period",
    "pim/viewEmployeeList": "Employee list", "pim/employees/count": "Employee count",
    "viewSalaryList": "Salary", "viewReportToDetails": "Report-to",
    "id": "ID", "employee-without-id": "Employee without an ID", "kpi": "KPI", "oauth-client": "OAuth client",
    "Approve-Approved": "Approve", "Reject-Rejected": "Reject",
    "Sh0rt!-Should have at least 8 characters": "Too short",
    "alllowercase1!-minimum 1 upper-case letter": "No capital letter",
    "NoNumbersHere!-minimum 1 number": "No number",
    "NoSpecial123-minimum 1 special character": "No special character",
}
HEADINGS = {screen.path: screen.heading for screen in SCREENS if screen.heading}


def label(param: str) -> str:
    """Describe a pytest parameter id. An id no rule covers is still tidied up, so a new test needs no change here."""
    param = re.sub(r"^chromium-?|-?chromium$", "", param)
    if param in EXACT or param in HEADINGS:
        return EXACT.get(param) or HEADINGS[param]
    if match := re.fullmatch(r"seed\.(\w+)-(.+)-(\d{3})", param):
        role, data, status = match.groups()
        return f"{ROLES.get(role, role)}: {DATA.get(data, data)}, {'allowed' if status == '200' else 'refused'}"
    if match := re.match(r"(view\w+)-(\d)-", param):
        section, index = match[1], int(match[2])
        if section == "viewQualifications" and index < len(QUALIFICATIONS):
            return QUALIFICATIONS[index]
        return EXACT.get(section) or _words(section)
    if match := re.fullmatch(r"([^/-]+)-\w+/\w+", param):  # "Leave List-leave/viewLeaveList"
        return match[1]
    return _words(param)


def _words(text: str) -> str:
    text = re.sub(r"^(view|search)(?=[A-Z])", "", text.split("/")[-1])
    text = re.sub(r"(?<=[a-z])(?=[A-Z])", " ", text).lower() if " " not in text else text
    text = re.sub(r"\bpass\b", "password", re.sub(r"[-_]", " ", text))
    return text[:1].upper() + text[1:]
