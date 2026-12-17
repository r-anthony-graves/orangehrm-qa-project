"""Tests for the testing process page. They need neither OrangeHRM nor a browser:

python -m pytest process_page -o addopts=
"""

from __future__ import annotations

from pathlib import Path

import pytest

from process_page.documents import (
    ROOT, Documents, DocumentError, load, read_cases, read_defects, read_matrix, read_requirements, read_scenarios, read_totals,
)

REQUIREMENT = """# Epic 9: User Interface

## Requirement 9.9: Buttons

**User story US-UI-009:** As a user, I want buttons that work so that I can trust them.

**Requirement:**
Buttons shall do what they say.

**Acceptance Criteria:**

* The **Save** button saves.
* The Cancel button cancels.

---
"""

CASE = """## TC-UI-009: Save Button

| Field | Details |
|---|---|
| Requirement ID | REQ-9.9 |
| Scenario ID | TS-UI-009 |
| Priority | Low |
| Test Type | Functional |
| Preconditions | User is logged in |
| Test Data | None |
| Runs against | Local + seed |
| Automated by | `tests/test_a.py::test_one`, `tests/site/test_b.py::test_two` |

### Test Steps

1. Click Save.
2. Look.

### Expected Result

It saves.

### Actual Result

As expected.

### Status

Pass (December 16, 2026)

---
"""


@pytest.fixture(scope="module")
def real() -> Documents:
    return load(ROOT)


# --- reading each document ---
def test_a_requirement_is_read_with_its_story():
    epics, (requirement,) = read_requirements(REQUIREMENT)
    assert epics == {9: "User Interface"}
    assert (requirement.id, requirement.epic, requirement.title) == ("REQ-9.9", 9, "Buttons")
    assert requirement.statement == "Buttons shall do what they say."
    assert requirement.criteria == ("The Save button saves.", "The Cancel button cancels.")
    assert requirement.story_id == "US-UI-009"
    assert requirement.story == "As a user, I want buttons that work so that I can trust them."


@pytest.mark.parametrize("missing", ["**User story US-UI-009:**", "**Requirement:**", "**Acceptance Criteria:**"])
def test_an_unreadable_requirement_is_reported_by_name(missing):
    with pytest.raises(DocumentError, match="REQ-9.9"):
        read_requirements(REQUIREMENT.replace(missing, "Something else"))


def test_a_written_case_is_read():
    (case,) = read_cases(CASE)
    assert (case.id, case.title, case.requirement, case.scenario) == ("TC-UI-009", "Save Button", "REQ-9.9", "TS-UI-009")
    assert case.tests == ("tests/test_a.py::test_one", "tests/site/test_b.py::test_two")
    assert (case.kind, case.runs_against, case.status) == ("Functional", "Local + seed", "Pass")
    assert case.steps == ("Click Save.", "Look.") and case.expected == "It saves."


def test_a_case_without_a_test_is_read():
    text = CASE.replace("`tests/test_a.py::test_one`, `tests/site/test_b.py::test_two`", "None").replace("Pass (", "Not Verified (")
    (case,) = read_cases(text)
    assert case.tests == () and case.status == "Not Verified"


@pytest.mark.parametrize("line", ["| Automated by |", "| Runs against |", "### Expected Result", "### Status"])
def test_an_incomplete_case_is_reported_by_name(line):
    with pytest.raises(DocumentError, match="TC-UI-009"):
        read_cases(CASE.replace(line, "| Other |" if line[0] == "|" else "### Other"))


def test_a_case_in_a_table_is_read():
    (case,) = read_cases("| TC-API-001 | REQ-11.1 | TS-API-001 | Refused (5 endpoints) | Security | Any | `test_api_auth.py::test_x` |\n")
    assert case.tests == ("tests/api/test_api_auth.py::test_x",) and case.status is None and case.steps == ()
    assert (case.title, case.kind, case.runs_against) == ("Refused (5 endpoints)", "Security", "Any")


def test_a_repeated_case_is_reported():
    with pytest.raises(DocumentError, match="TC-UI-009"):
        read_cases(CASE + CASE)


def matrix(cases: str, status: str = "Pass") -> str:
    return f"| REQ-6.4 | Hiring | Epic 6 | High | TS-REC-007 | {cases} | Test report | {status} |\n"


def test_ranges_and_lists_of_cases_are_expanded():
    (row,) = read_matrix(matrix("TC-SITE-068 to TC-SITE-070, TC-SITE-108"))
    assert row.cases == ("TC-SITE-068", "TC-SITE-069", "TC-SITE-070", "TC-SITE-108")
    assert (row.requirement, row.scenario, row.priority) == ("REQ-6.4", "TS-REC-007", "High")


@pytest.mark.parametrize("text, status, defect", [
    ("Pass", "Pass", None), ("Not Verified", "Not Verified", None),
    ("Fail (BUG-ORANGEHRM-003)", "Fail", "BUG-ORANGEHRM-003"),
    ("Pass (defects open: BUG-ORANGEHRM-001, BUG-ORANGEHRM-002; until fixed)", "Pass", None),
])
def test_notes_are_not_part_of_the_status(text, status, defect):
    (row,) = read_matrix(matrix("TC-SITE-068", text))
    assert (row.status, row.defect) == (status, defect)


def test_an_unknown_status_is_reported():
    with pytest.raises(DocumentError, match="TS-REC-007"):
        read_matrix(matrix("TC-SITE-068", "Maybe"))


# --- the project's own documents ---
def test_the_real_documents(real):
    assert (len(real.epics), len(real.requirements), len(real.scenarios)) == (17, 58, 89)
    assert (len(real.cases), len(real.defects), len(real.tests), len(real.knowledge)) == (188, 5, 175, 175)
    case = {c.id: c for c in real.cases}["TC-SITE-019"]
    assert case.requirement == "REQ-3.5"
    assert case.tests == ("tests/site/test_employee_profile.py::test_education_can_be_deleted",)


def test_real_totals(real):
    totals = real.totals
    assert (totals.cases, totals.passed, totals.failed, totals.not_verified) == (188, 182, 5, 1)
    assert (totals.results_passed, totals.results_expected_failures, totals.run_date) == (496, 5, "December 16, 2026")


def test_a_real_defect(real):
    defect = {d.id: d for d in real.defects}["BUG-ORANGEHRM-003"]
    assert (defect.severity, defect.status, defect.requirement, defect.cases) == ("Medium", "New", "REQ-3.5", ("TC-SITE-019",))
    assert defect.file.name.startswith("BUG-ORANGEHRM-003") and "Records Not Found" in defect.actual
    assert defect.expected.startswith("The record is deleted")


def test_a_real_explanation(real):
    entry = real.knowledge["test_education_can_be_deleted"]
    assert entry.title == "Education records can be deleted" and entry.anchor == "education-records-can-be-deleted"
    assert entry.checks.startswith("deleting an education record") and entry.page.name == "employee-records.md"


def test_real_tests_have_a_file_and_line(real):
    path, line = real.tests["test_education_can_be_deleted"]
    assert path.as_posix() == "tests/site/test_employee_profile.py"
    assert "def test_education_can_be_deleted" in (ROOT / path).read_text(encoding="utf-8").splitlines()[line - 1]


def test_a_missing_document_is_reported(tmp_path: Path):
    with pytest.raises(DocumentError, match="orangehrm-requirements.md"):
        load(tmp_path)
