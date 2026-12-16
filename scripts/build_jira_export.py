"""Build Jira and Xray import files from the QA documents in ``docs/``.

The documents stay the source of truth; this only reshapes them:

* ``jira/01-epics-and-stories.csv``  Jira CSV import: one epic per requirements epic, one story per requirement.
* ``jira/02-xray-tests.csv``         Xray Test Case Importer: one test per written test case, rows grouped by ``Issue Id``.
* ``jira/user-stories.md``           The same content, readable, with the coverage gaps listed.

Tests can only be linked to stories that already have Jira keys. After importing the stories, export them
from Jira as CSV and run::

    python scripts/build_jira_export.py --jira-export path/to/export.csv

which also writes ``jira/03-xray-tests-linked.csv`` with a ``Link Tests`` column.

No network access and no credentials: it reads and writes local files only.
"""

from __future__ import annotations

import argparse
import csv
import logging
import re
from dataclasses import dataclass, field
from pathlib import Path

log = logging.getLogger("jira-export")

ROOT = Path(__file__).resolve().parents[1]
REQUIREMENTS = ROOT / "docs" / "requirements" / "orangehrm-requirements.md"
TEST_CASES = ROOT / "docs" / "test-cases" / "orangehrm-test-cases.md"
MATRIX = ROOT / "docs" / "traceability" / "requirements-traceability-matrix.md"
OUT = ROOT / "jira"

PRIORITY_ORDER = ("High", "Medium", "Low")

# Requirement id -> (story id, as a, I want, so that). Ids already used in docs/jira are kept.
STORIES: dict[str, tuple[str, str, str, str]] = {
    "1.1": ("US-LOGIN-001", "registered user", "to log in with a valid username and password", "I can reach my OrangeHRM dashboard"),
    "1.2": ("US-LOGIN-002", "system owner", "incorrect credentials to be rejected with an error", "protected data is not exposed"),
    "1.3": ("US-LOGIN-003", "user", "to be told when the username or password is missing", "I can correct the form before signing in"),
    "1.4": ("US-LOGIN-004", "user", "to change my own password", "my account stays secure"),
    "2.1": ("US-DASH-001", "logged-in user", "to see the dashboard after signing in", "I know the login worked and can start work"),
    "2.2": ("US-DASH-002", "logged-in user", "to open my available modules from the side menu", "I can move around the application"),
    "2.3": ("US-DASH-003", "logged-in user", "shortcuts to my common tasks", "I can reach them quickly"),
    "3.1": ("US-PIM-001", "HR administrator", "to add a new employee", "their record exists from day one"),
    "3.2": ("US-PIM-003", "HR administrator", "mandatory employee fields to be enforced", "incomplete records are not saved"),
    "3.3": ("US-PIM-002", "HR administrator", "to search employees by name or employee id", "I can find a record quickly"),
    "3.4": ("US-PIM-004", "HR administrator", "to update an employee's information", "records stay accurate"),
    "3.5": ("US-PIM-005", "HR administrator", "to maintain every part of an employee's profile", "the record is complete"),
    "3.6": ("US-PIM-006", "HR administrator", "to end or remove employee records", "the list shows who really works here"),
    "3.7": ("US-PIM-007", "HR administrator", "to define my own employee reports", "I can answer questions without exporting everything"),
    "4.1": ("US-ADMIN-001", "system administrator", "to view system user accounts", "I can manage who has access"),
    "4.2": ("US-ADMIN-002", "system administrator", "to create a system user with a role and status", "a person can sign in with the right access"),
    "4.3": ("US-ADMIN-003", "system administrator", "required user fields and matching passwords to be enforced", "broken accounts are not created"),
    "4.4": ("US-ADMIN-004", "system administrator", "to disable or delete accounts", "people who leave lose access"),
    "4.5": ("US-ADMIN-005", "system administrator", "to maintain the lists other screens choose from", "users pick from correct options"),
    "4.6": ("US-ADMIN-006", "system administrator", "to configure OrangeHRM for my organization", "it matches how we work"),
    "5.1": ("US-LEAVE-001", "user", "to open the Leave module", "I can do my leave tasks"),
    "5.2": ("US-LEAVE-002", "employee", "to submit a leave request", "my time off can be approved"),
    "5.3": ("US-LEAVE-003", "employee", "to be told which leave fields are missing", "I do not submit an incomplete request"),
    "5.4": ("US-LEAVE-004", "supervisor", "to approve a direct report's leave request", "their time off is confirmed"),
    "5.5": ("US-LEAVE-005", "supervisor", "to reject leave that can't be granted", "the employee knows where they stand"),
    "5.6": ("US-LEAVE-006", "HR administrator", "to manage how much leave people have", "balances are right"),
    "6.1": ("US-REC-001", "recruiter", "to view candidate records", "I can follow the hiring pipeline"),
    "6.2": ("US-REC-002", "recruiter", "to add a candidate", "their application is tracked"),
    "6.3": ("US-REC-003", "recruiter", "to manage vacancies", "candidates can apply for real positions"),
    "6.4": ("US-REC-004", "recruiter", "to move candidates through each hiring step", "everyone knows where they stand"),
    "6.5": ("US-REC-005", "job applicant", "to apply online without an account", "I can be considered for the job"),
    "7.1": ("US-MYINFO-001", "logged-in user", "to view my personal information", "I can check what HR holds about me"),
    "7.2": ("US-MYINFO-002", "logged-in user", "to update my editable personal details", "my record stays current"),
    "8.1": ("US-VAL-001", "user", "clear messages when required fields are blank", "I know what to fix"),
    "8.2": ("US-VAL-002", "user", "invalid formats to be refused", "bad data does not reach the system"),
    "9.1": ("US-UI-001", "user", "a consistent layout across modules", "I do not have to relearn each screen"),
    "9.2": ("US-UI-002", "user", "buttons and links to do what their labels say", "I can trust the interface"),
    "10.1": ("US-LOGOUT-001", "logged-in user", "to log out", "my session ends"),
    "10.2": ("US-LOGOUT-002", "system owner", "protected pages to be blocked after logout", "nobody can reuse a closed session"),
    "11.1": ("US-API-001", "system owner", "the REST API to serve data only to authenticated callers", "data cannot be read anonymously"),
    "11.2": ("US-API-002", "API consumer", "list responses to follow one documented structure", "my client can parse them reliably"),
    "11.3": ("US-API-003", "API consumer", "invalid input to be rejected naming the offending field", "I can fix the request"),
    "11.4": ("US-API-004", "API consumer", "data to stay consistent across create, read, update and delete", "integrations can rely on it"),
    "11.5": ("US-API-005", "system owner", "API access and data limited by user role", "users see only what they are allowed to"),
    "12.1": ("US-TIME-001", "employee", "to submit my hours for approval", "my work is recorded"),
    "12.2": ("US-TIME-002", "project administrator", "to set up projects and activities", "people can log time against them"),
    "12.3": ("US-TIME-003", "manager", "reports of hours worked", "I can see where time goes"),
    "12.4": ("US-TIME-004", "employee", "to punch in and out", "my attendance is recorded"),
    "13.1": ("US-CLAIM-001", "employee", "to claim my work expenses", "I get paid back"),
    "13.2": ("US-CLAIM-002", "supervisor", "to approve or reject my team's claims", "only valid expenses are paid"),
    "14.1": ("US-PERF-001", "HR administrator", "to run performance reviews", "employees get structured feedback"),
    "14.2": ("US-PERF-002", "supervisor", "to log progress during the year", "reviews are based on evidence"),
    "15.1": ("US-DIR-001", "employee", "to look up colleagues", "I know who to contact"),
    "15.2": ("US-BUZZ-001", "employee", "to share news with colleagues", "we stay connected"),
    "16.1": ("US-MAINT-001", "system owner", "maintenance tasks to need the password again", "an unattended session can't destroy data"),
    "16.2": ("US-MAINT-002", "data protection officer", "personal data to be purged or exported on request", "we meet privacy obligations"),
    "17.1": ("US-SITE-001", "user", "every screen to open without errors", "I can rely on the whole application"),
    "17.2": ("US-SITE-002", "system owner", "screens limited by role", "employees can't reach administrator functions"),
}


@dataclass
class Requirement:
    req_id: str
    epic: int
    name: str
    statement: str
    criteria: list[str]
    priority: str = "Medium"
    cited_tests: list[str] = field(default_factory=list)  # test case ids the matrix cites for it


@dataclass
class TestCase:
    tc_id: str
    title: str
    req_id: str
    priority: str
    test_type: str  # Xray: "Manual" (steps) or "Generic" (automated definition)
    preconditions: str = ""
    data: str = ""
    steps: list[str] = field(default_factory=list)
    expected: str = ""
    automated_in: str = ""


def read(path: Path) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"source document not found: {path}")
    return path.read_text(encoding="utf-8")


def parse_requirements(text: str) -> tuple[dict[int, str], list[Requirement]]:
    epics = {int(n): name.strip() for n, name in re.findall(r"(?m)^# Epic (\d+): (.+)$", text)}
    requirements: list[Requirement] = []
    for block in re.split(r"(?m)^(?=## Requirement )", text)[1:]:
        block = re.split(r"(?m)^# ", block)[0]  # stop at the next epic
        head = re.match(r"## Requirement (\d+)\.(\d+): (.+)", block)
        statement = re.search(r"\*\*Requirement:\*\*\s*\n(.+)", block)
        criteria_part = block.split("**Acceptance Criteria:**")
        if not head or not statement or len(criteria_part) != 2:
            raise ValueError(f"requirement block is not in the expected shape: {block.splitlines()[0]}")
        criteria = [c.replace("**", "").strip() for c in re.findall(r"(?m)^\* (.+)$", criteria_part[1])]
        epic = int(head.group(1))
        requirements.append(Requirement(f"{epic}.{head.group(2)}", epic, head.group(3).strip(),
                                        statement.group(1).strip(), criteria))
    return epics, requirements


def apply_matrix(text: str, requirements: list[Requirement]) -> None:
    """Take each requirement's highest priority and the test case ids the matrix cites."""
    by_id = {r.req_id: r for r in requirements}
    priorities: dict[str, set[str]] = {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("| REQ-") or len(cells) < 8:
            continue
        req = by_id.get(cells[0].removeprefix("REQ-"))
        if req is None:
            raise ValueError(f"matrix cites a requirement that is not in the requirements document: {cells[0]}")
        priorities.setdefault(req.req_id, set()).add(cells[3])
        cited = cells[5].replace("Future ", "")
        span = re.fullmatch(r"(TC-[A-Z]+-)(\d+) to TC-[A-Z]+-(\d+)", cited)
        ids = ([f"{span[1]}{n:03d}" for n in range(int(span[2]), int(span[3]) + 1)] if span
               else re.findall(r"TC-[A-Z]+-\d+", cited))
        req.cited_tests.extend(i for i in ids if i not in req.cited_tests)
    for req in requirements:
        found = priorities.get(req.req_id, set())
        req.priority = next((p for p in PRIORITY_ORDER if p in found), "Medium")


def _section(block: str, heading: str) -> str:
    match = re.search(rf"(?ms)^### {heading}\s*\n(.*?)(?=^### |^---|\Z)", block)
    return match.group(1).strip() if match else ""


def parse_test_cases(text: str) -> list[TestCase]:
    cases: list[TestCase] = []
    for block in re.split(r"(?m)^(?=## TC-)", text)[1:]:
        head = re.match(r"## (TC-[A-Z]+-\d+): (.+)", block)
        if not head:
            raise ValueError(f"unreadable test case heading: {block.splitlines()[0]}")
        fields = dict(re.findall(r"(?m)^\| ([A-Za-z ]+?) \| (.+?) \|$", block.split("###")[0]))
        steps = re.findall(r"(?m)^\d+\. (.+)$", _section(block, "Test Steps"))
        expected = _section(block, "Expected Result")
        if not steps or not expected:
            raise ValueError(f"{head.group(1)} has no steps or no expected result")
        cases.append(TestCase(
            tc_id=head.group(1), title=head.group(2).strip(), req_id=fields["Requirement ID"].removeprefix("REQ-"),
            priority=fields.get("Priority", "Medium"), test_type="Manual",
            preconditions=fields.get("Preconditions", ""), data=fields.get("Test Data", ""),
            steps=steps, expected=expected, automated_in=fields.get("Automated In", "").strip("`")))
    # Automated-only cases are one table row each: | TC | REQ | TS | title | type | runs on | `file::test` |
    row = re.compile(r"(?m)^\| (TC-(?:API|SITE)-\d+) \| REQ-([\d.]+) \| [\w-]+ \| (.+?) \| (\w+) \| (.+?) \| `(.+?)` \|$")
    for tc_id, req_id, title, kind, target, node in row.findall(text):
        cases.append(TestCase(
            tc_id=tc_id, title=title, req_id=req_id, priority="High" if kind == "Security" else "Medium",
            test_type="Generic", preconditions=f"Target: {target}", automated_in=f"tests/{'api' if tc_id.startswith('TC-API') else 'site'}/{node}"))
    ids = [c.tc_id for c in cases]
    duplicates = sorted({i for i in ids if ids.count(i) > 1})
    if duplicates:
        raise ValueError(f"duplicate test case ids: {duplicates}")
    return cases


def write_csv(path: Path, header: list[str], rows: list[list[str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)
    log.info("wrote %s (%d rows)", path.relative_to(ROOT), len(rows))


def story_description(req: Requirement) -> str:
    _, role, want, benefit = STORIES[req.req_id]
    criteria = "\n".join(f"- {c}" for c in req.criteria)
    return (f"As a {role}, I want {want} so that {benefit}.\n\n"
            f"Requirement REQ-{req.req_id}: {req.statement}\n\nAcceptance criteria:\n{criteria}")


def write_stories(epics: dict[int, str], requirements: list[Requirement]) -> None:
    header = ["Issue Id", "Issue Type", "Summary", "Description", "Priority", "Parent", "Labels", "Labels"]
    rows: list[list[str]] = []
    for number, name in sorted(epics.items()):
        rows.append([str(number), "Epic", name, f"OrangeHRM QA portfolio, epic {number}: {name}.", "Medium", "",
                     "orangehrm", f"epic-{number:02d}"])
    for offset, req in enumerate(requirements, start=101):
        story_id = STORIES[req.req_id][0]
        rows.append([str(offset), "Story", f"{story_id}: {req.name}", story_description(req), req.priority,
                     str(req.epic), "orangehrm", f"REQ-{req.req_id}"])
    write_csv(OUT / "01-epics-and-stories.csv", header, rows)


def write_tests(path: Path, epics: dict[int, str], cases: list[TestCase], story_keys: dict[str, str] | None = None) -> None:
    header = ["Issue Id", "Summary", "Test Type", "Priority", "Labels", "Test Repository Folder", "Description",
              "Action", "Data", "Result", "Unstructured Definition", "Story ID"]
    if story_keys is not None:
        header.append("Link Tests")
    rows: list[list[str]] = []
    for issue_id, case in enumerate(cases, start=1):
        story_id = STORIES[case.req_id][0]
        folder = epics[int(case.req_id.split(".")[0])].replace("/", "-")
        description = f"{case.tc_id} (REQ-{case.req_id}, {story_id})"
        if case.preconditions:
            description += f"\nPreconditions: {case.preconditions}"
        if case.automated_in:
            description += f"\nAutomated in: {case.automated_in}"
        label = "automated" if case.automated_in else "manual"
        first = [str(issue_id), f"{case.tc_id}: {case.title}", case.test_type, case.priority, label, folder, description]
        if case.test_type == "Generic":
            row = [*first, "", "", "", case.automated_in, story_id]
            rows.append([*row, story_keys[story_id]] if story_keys is not None else row)
            continue
        for index, step in enumerate(case.steps):
            # Test-level fields go on the first row of a group only; later rows carry the step and the group id.
            lead = first if index == 0 else [str(issue_id), "", "", "", "", "", ""]
            row = [*lead, step, case.data if index == 0 else "",
                   case.expected if index == len(case.steps) - 1 else "", "", story_id if index == 0 else ""]
            if story_keys is not None:
                row.append(story_keys[story_id] if index == 0 else "")
            rows.append(row)
    write_csv(path, header, rows)


def coverage_gaps(requirements: list[Requirement], cases: list[TestCase]) -> tuple[list[str], list[tuple[str, list[str]]]]:
    """(requirements with no written test case, test ids the matrix cites that were never written)."""
    written = {c.tc_id for c in cases}
    covered = {c.req_id for c in cases}
    untested = [r.req_id for r in requirements if r.req_id not in covered]
    missing = [(r.req_id, [t for t in r.cited_tests if t not in written]) for r in requirements]
    return untested, [(req, ids) for req, ids in missing if ids]


def write_markdown(epics: dict[int, str], requirements: list[Requirement], cases: list[TestCase]) -> None:
    lines = ["# OrangeHRM User Stories and Test Cases", "",
             "Generated by `python scripts/build_jira_export.py` from `docs/`. Edit the source documents, not this file.",
             "", f"{len(epics)} epics, {len(requirements)} stories, {len(cases)} test cases.", ""]
    for number, name in sorted(epics.items()):
        lines += [f"## Epic {number}: {name}", ""]
        for req in (r for r in requirements if r.epic == number):
            story_id, role, want, benefit = STORIES[req.req_id]
            lines += [f"### {story_id}: {req.name}", "", f"As a {role}, I want {want} so that {benefit}.", "",
                      f"Requirement REQ-{req.req_id}, priority {req.priority}.", "", "**Acceptance criteria**", ""]
            lines += [f"- {c}" for c in req.criteria]
            tests = [f"- {c.tc_id}: {c.title}{' (automated)' if c.automated_in else ''}" for c in cases if c.req_id == req.req_id]
            lines += ["", "**Test cases**", ""] + (tests or ["- None written yet."]) + [""]
    untested, missing = coverage_gaps(requirements, cases)
    lines += ["## Coverage gaps", "",
              "Stories with no written test case: " + (", ".join(STORIES[r][0] for r in untested) or "none") + ".", "",
              "Test cases the traceability matrix cites but that are not written in `docs/test-cases/`:", ""]
    lines += [f"- REQ-{req}: {', '.join(ids)}" for req, ids in missing] or ["- none"]
    (OUT / "user-stories.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    log.info("wrote jira/user-stories.md (%d untested stories)", len(untested))


def story_keys_from_export(path: Path) -> dict[str, str]:
    """Map story id -> Jira key from a Jira CSV export (needs the ``Issue key`` and ``Summary`` columns)."""
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = {name.lower(): name for name in reader.fieldnames or []}
        key_column = columns.get("issue key") or columns.get("key") or columns.get("work item key")
        if not key_column or "summary" not in columns:
            raise ValueError(f"{path.name} needs 'Issue key' and 'Summary' columns; found {reader.fieldnames}")
        keys: dict[str, str] = {}
        for row in reader:
            match = re.match(r"(US-[A-Z]+-\d+):", row[columns["summary"]] or "")
            if match:
                if match.group(1) in keys:
                    raise ValueError(f"{match.group(1)} appears twice in the export: stories were imported twice?")
                keys[match.group(1)] = row[key_column]
    return keys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--jira-export", type=Path, help="CSV export of the imported stories, to link tests to them")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        epics, requirements = parse_requirements(read(REQUIREMENTS))
        unmatched = sorted({r.req_id for r in requirements} ^ set(STORIES))
        if unmatched:
            raise ValueError(f"requirements and STORIES are out of step for: {unmatched}")
        apply_matrix(read(MATRIX), requirements)
        cases = sorted(parse_test_cases(read(TEST_CASES)), key=lambda c: (int(c.req_id.split(".")[0]), c.tc_id))
        OUT.mkdir(exist_ok=True)
        write_stories(epics, requirements)
        write_tests(OUT / "02-xray-tests.csv", epics, cases)
        write_markdown(epics, requirements, cases)
        if args.jira_export:
            keys = story_keys_from_export(args.jira_export)
            needed = {STORIES[c.req_id][0] for c in cases}
            if needed - set(keys):
                raise ValueError(f"the export lacks these stories: {sorted(needed - set(keys))}")
            write_tests(OUT / "03-xray-tests-linked.csv", epics, cases, keys)
    except (OSError, ValueError, KeyError) as error:
        log.error("%s", error)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
