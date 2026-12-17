"""Tests for the testing process page. They need neither OrangeHRM nor a browser:

python -m pytest process_page -o addopts=
"""

from __future__ import annotations

import json
import logging
import re
import shutil
from collections import Counter
from dataclasses import replace
from pathlib import Path

import pytest

from process_page import __main__ as command
from process_page import trace
from process_page.documents import (
    MATRIX, ROOT, SUMMARY, Case, Defect, Documents, DocumentError, Knowledge, Requirement, Row, Scenario, Totals, load,
    read_cases, read_matrix, read_requirements, read_totals,
)
from process_page.markup import inline, to_html
from process_page.trace import GITHUB, link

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
    assert (case.id, case.title, case.requirement, case.scenarios) == ("TC-UI-009", "Save Button", "REQ-9.9", ("TS-UI-009",))
    assert case.tests == ("tests/test_a.py::test_one", "tests/site/test_b.py::test_two")
    assert (case.kind, case.runs_against, case.status) == ("Functional", "Local + seed", "Pass")
    assert case.steps == ("Click Save.", "Look.") and case.expected == "It saves."


@pytest.mark.parametrize("old, new", [
    ("| Test Data | None |", "| Test Data | one | two |"),
    ("1. Click Save.", "1. Click Save.\n   Then wait."),
    ("1. Click Save.", "- Click Save."),
])
def test_text_the_page_would_lose_is_reported(old, new):
    with pytest.raises(DocumentError, match="TC-UI-009"):
        read_cases(CASE.replace(old, new))


def test_a_case_can_cover_two_scenarios():
    (case,) = read_cases(CASE.replace("| TS-UI-009 |", "| TS-UI-009 / TS-UI-010 |"))
    assert case.scenarios == ("TS-UI-009", "TS-UI-010")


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
    assert (len(real.epics), len(real.requirements), len(real.scenarios)) == (18, 66, 102)
    assert (len(real.cases), len(real.defects), len(real.tests), len(real.knowledge)) == (218, 10, 205, 205)
    case = {c.id: c for c in real.cases}["TC-SITE-019"]
    assert case.requirement == "REQ-3.5"
    assert case.tests == ("tests/site/test_employee_profile.py::test_education_can_be_deleted",)


def test_real_totals(real):
    totals = real.totals
    assert (totals.cases, totals.passed, totals.failed, totals.not_verified) == (218, 207, 10, 1)
    assert (totals.results_passed, totals.results_expected_failures, totals.run_date) == (532, 14, "December 17, 2026")


def test_two_run_dates_are_reported():
    summary, matrix_text = ((ROOT / name).read_text(encoding="utf-8") for name in (SUMMARY, MATRIX))
    other = re.sub(r"(\| Execution Date \|) [^|]+\|", r"\1 December 1, 2026 |", summary)
    with pytest.raises(DocumentError, match="December 1, 2026"):
        read_totals(other, matrix_text)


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


# --- linking them ---
WALK = (("US-UI-009", "TC-UI-009"),)
FILES = {"tests/test_a.py", "docs/knowledge-base/ui.md", "docs/bug-reports/BUG-9.md"}


@pytest.fixture
def small(monkeypatch) -> Documents:
    """The smallest valid project: one case that passed, and one that found a defect."""
    monkeypatch.setattr(trace, "tracked_files", lambda root: FILES)
    page = ROOT / "docs/knowledge-base/ui.md"
    cases = tuple(Case(i, f"Title {i}", "REQ-9.9", ("TS-UI-009",), "Functional", "Any", (f"tests/test_a.py::{t}",), status="Pass")
                  for i, t in (("TC-UI-009", "test_one"), ("TC-UI-010", "test_two")))
    return Documents(
        epics={9: "User Interface"},
        requirements=(Requirement("REQ-9.9", 9, "Buttons", "Buttons work.", ("It saves.",), "US-UI-009", "As a user, ..."),),
        scenarios=(Scenario("TS-UI-009", "REQ-9.9", "Buttons"),),
        cases=(cases[0], replace(cases[1], status=None)),
        rows=(Row("REQ-9.9", "TS-UI-009", "Low", ("TC-UI-009", "TC-UI-010"), "Pass", None),),
        defects=(Defect("BUG-9", "It breaks", "High", "New", "REQ-9.9", ("TC-UI-010",), ROOT / "docs/bug-reports/BUG-9.md", "a", "b"),),
        totals=Totals(2, 1, 1, 0, 10, 1, "December 16, 2026"),
        knowledge={t: Knowledge(t, t, "checks", "limits", page, "anchor") for t in ("test_one", "test_two")},
        tests={"test_one": (Path("tests/test_a.py"), 7), "test_two": (Path("tests/test_a.py"), 9)},
        plan="")


def test_items_are_linked_both_ways(small):
    data = link(small, ROOT, WALK)
    story, requirement, defect = data["stories"][0], data["requirements"][0], data["defects"][0]
    first, second = data["cases"]
    assert story["requirement"] == "REQ-9.9" and requirement["story"] == "US-UI-009" == first["story"]
    assert story["cases"] == requirement["cases"] == ["TC-UI-009", "TC-UI-010"]
    assert story["defects"] == requirement["defects"] == second["defects"] == ["BUG-9"] and first["defects"] == []
    assert defect["cases"] == ["TC-UI-010"] and data["epics"] == [{"id": 9, "title": "User Interface", "stories": ["US-UI-009"]}]
    assert data["walks"] == [{"story": "US-UI-009", "case": "TC-UI-009", "defect": None}]


def test_a_defect_decides_the_result_even_on_a_passing_row(small):
    assert [c["result"] for c in link(small, ROOT, WALK)["cases"]] == ["Passed", "Failed: known defect"]


def test_a_case_shows_its_test_code_and_explanation(small):
    (test,) = link(small, ROOT, WALK)["cases"][0]["tests"]
    assert test == {"name": "test_one", "url": f"{GITHUB}tests/test_a.py#L7", "checks": "checks", "limits": "limits",
                    "entry": f"{GITHUB}docs/knowledge-base/ui.md#anchor"}


def broken(docs: Documents, what: str) -> Documents:
    """The valid project with one thing wrong."""
    first, second = docs.cases
    row, defect = docs.rows[0], docs.defects[0]
    changes = {
        "requirement of a case": {"cases": (replace(first, requirement="REQ-0.0"), second)},
        "scenario of a case": {"cases": (replace(first, scenarios=("TS-NO-000",)), second)},
        "requirement of a scenario": {"scenarios": (*docs.scenarios, Scenario("TS-NO-000", "REQ-0.0", "x"))},
        "requirement of a row": {"rows": (row, replace(row, requirement="REQ-0.0"))},
        "case of a row": {"rows": (replace(row, cases=(*row.cases, "TC-NO-000")),)},
        "defect of a row": {"rows": (row, replace(row, cases=("TC-UI-010",), status="Fail", defect="BUG-0"))},
        "case of a defect": {"defects": (replace(defect, cases=("TC-UI-010", "TC-NO-000")),)},
        "test": {"cases": (replace(first, tests=("tests/test_a.py::test_gone",)), second)},
        "file of a test": {"cases": (replace(first, tests=("tests/test_b.py::test_one",)), second)},
        "explanation": {"knowledge": {"test_two": docs.knowledge["test_two"]}},
        "requirement without a case": {"requirements": (*docs.requirements, replace(docs.requirements[0], id="REQ-0.0", story_id="US-NO-000"))},
        "repeated story": {"requirements": (*docs.requirements, replace(docs.requirements[0], id="REQ-0.0"))},
        "case without a result": {"rows": (replace(row, cases=("TC-UI-010",)),)},
        "failure without a defect": {"defects": (), "rows": (replace(row, cases=("TC-UI-009",)), replace(row, cases=("TC-UI-010",), status="Fail"))},
        "unknown place to run": {"cases": (replace(first, runs_against="Somewhere"), second)},
    }
    return replace(docs, **changes[what])


@pytest.mark.parametrize("what, named", [
    ("requirement of a case", "REQ-0.0"), ("scenario of a case", "TS-NO-000"), ("requirement of a scenario", "REQ-0.0"),
    ("requirement of a row", "REQ-0.0"), ("case of a row", "TC-NO-000"), ("defect of a row", "BUG-0"),
    ("case of a defect", "TC-NO-000"), ("test", "test_gone"), ("file of a test", "tests/test_b.py"), ("explanation", "test_one"),
    ("requirement without a case", "REQ-0.0"), ("repeated story", "US-UI-009"), ("case without a result", "TC-UI-009"),
    ("failure without a defect", "TC-UI-010"), ("unknown place to run", "Somewhere"),
])
def test_broken_links_and_gaps_stop_the_build(small, what, named):
    with pytest.raises(DocumentError, match=named):
        link(broken(small, what), ROOT, WALK)


def test_contradicting_status_stops_the_build(small):
    rows = (replace(small.rows[0], status="Not Verified"),)
    with pytest.raises(DocumentError, match="TC-UI-009.*Pass.*Not Verified"):
        link(replace(small, rows=rows), ROOT, WALK)


def test_two_different_results_for_one_case_stop_the_build(small):
    scenario = replace(small.scenarios[0], id="TS-UI-010")
    row = Row("REQ-9.9", "TS-UI-010", "Low", ("TC-UI-009",), "Not Verified", None)
    docs = replace(small, scenarios=(*small.scenarios, scenario), rows=(*small.rows, row))
    with pytest.raises(DocumentError, match="TC-UI-009.*TS-UI-009.*TS-UI-010"):
        link(docs, ROOT, WALK)


def test_pass_without_a_test_stops_the_build(small):
    with pytest.raises(DocumentError, match="TC-UI-009.*no test"):
        link(replace(small, cases=(replace(small.cases[0], tests=()), small.cases[1])), ROOT, WALK)


def test_wrong_totals_stop_the_build(small):
    with pytest.raises(DocumentError, match="passed.*2.*1"):
        link(replace(small, totals=replace(small.totals, passed=2)), ROOT, WALK)


@pytest.mark.parametrize("file", sorted(FILES))
def test_untracked_files_are_not_linked(small, monkeypatch, file):
    monkeypatch.setattr(trace, "tracked_files", lambda root: FILES - {file})
    with pytest.raises(DocumentError, match=file):
        link(small, ROOT, WALK)


def test_a_walk_must_follow_real_links(small):
    with pytest.raises(DocumentError, match="TC-NO-000"):
        link(small, ROOT, (("US-UI-009", "TC-NO-000"),))


def test_every_problem_is_listed_at_once(small):
    docs = replace(small, cases=(replace(small.cases[0], scenarios=("TS-NO-000",)), replace(small.cases[1], tests=("tests/test_a.py::test_gone",))))
    with pytest.raises(DocumentError) as error:
        link(docs, ROOT, WALK)
    assert "TS-NO-000" in str(error.value) and "test_gone" in str(error.value)


def test_real_results(real):
    data = link(real, ROOT)
    assert Counter(c["result"] for c in data["cases"]) == {"Passed": 207, "Failed: known defect": 10, "Not verified": 1}
    assert {c["id"] for c in data["cases"] if c["result"].startswith("Failed")} == {
        "TC-API-024", "TC-API-025", "TC-SITE-019", "TC-SITE-020", "TC-SITE-045",
        "TC-ERR-001", "TC-ERR-006", "TC-ERR-011", "TC-ERR-021", "TC-ERR-030"}
    assert [(w["story"], w["case"], w["defect"]) for w in data["walks"]] == [
        ("US-PIM-005", "TC-SITE-019", "BUG-ORANGEHRM-003"), ("US-API-003", "TC-API-024", "BUG-ORANGEHRM-002"),
        ("US-SITE-002", "TC-SITE-121", None), ("US-ERR-001", "TC-ERR-001", "BUG-ORANGEHRM-006")]
    assert (data["totals"]["stories"], data["totals"]["tests"], data["totals"]["defects"]) == (66, 205, 10)


# --- showing the test plan ---
DOC = ROOT / "docs/test-plan/orangehrm-test-plan.md"


def test_text_is_escaped():
    assert inline("a < b & `</script>`", DOC, ROOT) == "a &lt; b &amp; <code>&lt;/script&gt;</code>"


def test_bold_and_code_are_kept():
    assert inline("**Never** run `a ** b` here", DOC, ROOT) == "<strong>Never</strong> run <code>a ** b</code> here"


@pytest.mark.parametrize("target, address", [
    ("../traceability/requirements-traceability-matrix.md", GITHUB + "docs/traceability/requirements-traceability-matrix.md"),
    ("../test-execution/run-options.md#run-by-role", GITHUB + "docs/test-execution/run-options.md#run-by-role"),
    ("https://www.orangehrm.com/", "https://www.orangehrm.com/"),
])
def test_links_are_turned_into_public_addresses(target, address):
    assert inline(f"See [it]({target}).", DOC, ROOT) == f'See <a href="{address}">it</a>.'


@pytest.mark.parametrize("target", ["javascript:alert(1)", "http://www.orangehrm.com/", "https://example.com", "https://www.orangehrm.com.example.com/",
                                    "//example.com", "../no-such-file.md", "../../../outside.md"])
def test_other_addresses_are_refused(target):
    with pytest.raises(DocumentError, match="link"):
        inline(f"[x]({target})", DOC, ROOT)


def test_headings_lists_tables_and_code():
    text = "# Plan\n\nOne\ntwo.\n\n- a\n- **b**\n\n1. c\n\n| H |\n|---|\n| <x> |\n\n---\n\n```powershell\na < b\n\n# c\n```\n"
    assert to_html(text, DOC, ROOT) == (
        "<h2>Plan</h2>\n<p>One two.</p>\n<ul><li>a</li><li><strong>b</strong></li></ul>\n<ol><li>c</li></ol>\n"
        '<div class="scroll"><table><thead><tr><th>H</th></tr></thead><tbody><tr><td>&lt;x&gt;</td></tr></tbody></table></div>\n'
        "<pre><code>a &lt; b\n\n# c</code></pre>")


@pytest.mark.parametrize("text", ["<b>x</b>", "![x](y.png)", "- a\n  - b", "> quote", "```\nnever closed"])
def test_unsupported_formatting_is_refused_with_its_line(text):
    with pytest.raises(DocumentError, match="orangehrm-test-plan.md, line [34]"):
        to_html("Fine.\n\n" + text, DOC, ROOT)


def test_the_real_test_plan_can_be_shown(real):
    html = to_html(real.plan, DOC, ROOT)
    assert "<h3>Test Approach</h3>" in html and "Jira" not in html and "5.9.1" in html


# --- building the page ---
ALLOWED = re.compile(r"#|https://github\.com/r-anthony-graves/orangehrm-qa-project|https://www\.orangehrm\.com/|https://opensource-demo\.orangehrmlive\.com")


@pytest.fixture
def copy(tmp_path: Path, monkeypatch) -> Path:
    """A copy of what the page is built from, so a test can damage it."""
    for folder in ("docs", "tests"):
        shutil.copytree(ROOT / folder, tmp_path / folder, ignore=shutil.ignore_patterns("__pycache__", "images", "index.html"))
    for file in ("scripts/seed_local_data.py", "README.md"):
        (tmp_path / file).parent.mkdir(exist_ok=True)
        shutil.copy(ROOT / file, tmp_path / file)
    files = trace.tracked_files(ROOT)
    monkeypatch.setattr(trace, "tracked_files", lambda root: files)
    return tmp_path


def page_data(html: str) -> dict:
    return json.loads(re.search(r'<script type="application/json" id="data">(.*?)</script>', html, re.S)[1])


def test_build_writes_the_page(copy):
    assert command.main([], copy) == 0
    raw = (copy / "docs/index.html").read_bytes()
    assert b"\r" not in raw and b"__DATA__" not in raw
    data = page_data(raw.decode("utf-8"))
    assert len(data["cases"]) == 218 and "<h3>Scope</h3>" in data["plan"]
    assert data["approach"].startswith("<p>Testing is based on risk") and "<h3>" not in data["approach"]


def test_a_table_in_a_defect_report_stays_a_table(copy):
    defect = {d["id"]: d for d in page_data(command.render(copy))["defects"]}["BUG-ORANGEHRM-002"]
    assert "<th>" in defect["actual"] and "|---" not in defect["actual"]


def test_emphasis_is_shown_and_a_lone_star_is_kept():
    assert inline("blames the *fields*, not 2 * 3", ROOT / "README.md", ROOT) == "blames the <em>fields</em>, not 2 * 3"


def test_limits_that_only_name_the_defect_are_left_out(copy):
    """The page already links the defect, so the sentence would say nothing new."""
    limits = [t["limits"] for c in page_data(command.render(copy))["cases"] for t in c["tests"]]
    assert any(limits) and [text for text in limits if text.startswith("See BUG-")] == []


def test_the_same_documents_give_the_same_page(copy):
    assert command.render(copy) == command.render(copy)


def test_a_problem_leaves_the_old_page_alone(copy, caplog):
    page, plan = copy / "docs/index.html", copy / "docs/test-plan/orangehrm-test-plan.md"
    page.write_bytes(b"old page")
    plan.write_text("<b>x</b>", encoding="utf-8")
    assert command.main([], copy) == 1
    assert page.read_bytes() == b"old page" and "orangehrm-test-plan.md, line 1" in caplog.text
    assert [p.name for p in page.parent.glob("*.tmp")] == []


def test_check_passes_on_a_current_page_with_windows_line_endings(copy):
    command.main([], copy)
    page = copy / "docs/index.html"
    page.write_bytes(page.read_bytes().replace(b"\n", b"\r\n"))
    assert command.main(["--check"], copy) == 0


def test_check_reports_an_old_page_without_writing(copy, caplog):
    page = copy / "docs/index.html"
    page.write_bytes(b"old page")
    assert command.main(["--check"], copy) == 1
    assert page.read_bytes() == b"old page" and "python -m process_page" in caplog.text


def test_check_reports_a_missing_page(copy, caplog):
    assert command.main(["--check"], copy) == 1
    assert not (copy / "docs/index.html").exists() and "python -m process_page" in caplog.text


def test_document_text_cannot_end_the_script(copy):
    requirements = copy / "docs/requirements/orangehrm-requirements.md"
    requirements.write_text(requirements.read_text(encoding="utf-8").replace("Valid User Login", "Login </script><script>alert(1)", 1), encoding="utf-8")
    html = command.render(copy)
    assert "alert(1)" in html and "</script><script>alert(1)" not in html
    assert page_data(html)["stories"][0]["title"] == "Login </script><script>alert(1)"


def test_the_page_is_self_contained():
    html = command.render(ROOT)
    for forbidden in ("src=", "@import", "url(", "fetch(", "XMLHttpRequest", "<form", "document.cookie", "@gmail", "localhost", "F:\\", "C:\\"):
        assert forbidden not in html, forbidden
    addresses = re.findall(r'href=\\?"([^"\\]+)', html) + re.findall(r"https?://[^\s\"'<>\\)`]+", html)
    assert addresses and [a for a in addresses if not ALLOWED.match(a)] == []
