"""Reads the documents in ``docs/`` into linked records.

Anything that can't be read raises :class:`DocumentError` naming the item, so a typo never becomes a gap on the page.
"""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from scripts.check_knowledge_base import find_entries, find_tests, heading_anchors

ROOT = Path(__file__).resolve().parent.parent
REQUIREMENTS = "docs/requirements/orangehrm-requirements.md"
SCENARIOS = "docs/test-scenarios/test-scenarios.md"
CASES = "docs/test-cases/orangehrm-test-cases.md"
MATRIX = "docs/traceability/requirements-traceability-matrix.md"
SUMMARY = "docs/test-execution/test-execution-summary.md"
PLAN = "docs/test-plan/orangehrm-test-plan.md"
DEFECTS = "docs/bug-reports/README.md"
KNOWLEDGE = "docs/knowledge-base"

STATUSES = ("Not Verified", "Pass", "Fail")
CASE_ID = r"TC-[A-Z]+-\d+"


class DocumentError(ValueError):
    """A document can't be read, or disagrees with another one."""


@dataclass(frozen=True)
class Requirement:
    id: str
    epic: int
    title: str
    statement: str
    criteria: tuple[str, ...]
    story_id: str
    story: str


@dataclass(frozen=True)
class Scenario:
    id: str
    requirement: str
    title: str


@dataclass(frozen=True)
class Case:
    id: str
    title: str
    requirement: str
    scenarios: tuple[str, ...]
    kind: str
    runs_against: str
    tests: tuple[str, ...]
    preconditions: str = ""
    data: str = ""
    steps: tuple[str, ...] = ()
    expected: str = ""
    status: str | None = None  # None when the document gives no status, as in the tables of automated cases


@dataclass(frozen=True)
class Row:
    """One line of the traceability matrix."""

    requirement: str
    scenario: str
    priority: str
    cases: tuple[str, ...]
    status: str
    defect: str | None


@dataclass(frozen=True)
class Defect:
    id: str
    title: str
    severity: str
    status: str
    requirement: str
    cases: tuple[str, ...]
    file: Path
    expected: str  # Markdown, like ``actual``: reports use lists, tables and code
    actual: str


@dataclass(frozen=True)
class Totals:
    cases: int
    passed: int
    failed: int
    not_verified: int
    results_passed: int
    results_expected_failures: int
    run_date: str


@dataclass(frozen=True)
class Knowledge:
    """What the knowledge base says about one test."""

    test: str
    title: str
    checks: str
    limits: str
    page: Path
    anchor: str


@dataclass(frozen=True)
class Documents:
    epics: dict[int, str]
    requirements: tuple[Requirement, ...]
    scenarios: tuple[Scenario, ...]
    cases: tuple[Case, ...]
    rows: tuple[Row, ...]
    defects: tuple[Defect, ...]
    totals: Totals
    knowledge: dict[str, Knowledge]
    tests: dict[str, tuple[Path, int]]
    plan: str


def plain(text: str) -> str:
    """The words without Markdown's marks: links keep their text, bold and code lose their symbols."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return text.replace("**", "").replace("`", "").strip()


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _rows(text: str, start: str) -> list[list[str]]:
    """The table lines whose first cell starts with ``start``."""
    return [_cells(line) for line in text.splitlines() if line.startswith(f"| {start}")]


def _section(block: str, heading: str, level: str = "###") -> str:
    match = re.search(rf"(?ms)^{level} {re.escape(heading)}\s*\n(.*?)(?=^#{{1,{len(level)}}} |^---|\Z)", block)
    return match[1].strip() if match else ""


def read_requirements(text: str) -> tuple[dict[int, str], tuple[Requirement, ...]]:
    epics = {int(number): name.strip() for number, name in re.findall(r"(?m)^# Epic (\d+): (.+)$", text)}
    requirements = []
    for block in re.split(r"(?m)^(?=## Requirement )", text)[1:]:
        block = re.split(r"(?m)^# ", block)[0]  # stop at the next epic
        head = re.match(r"## Requirement (\d+)\.(\d+): (.+)", block)
        if not head:
            raise DocumentError(f"unreadable requirement heading: {block.splitlines()[0]}")
        name = f"REQ-{head[1]}.{head[2]}"
        story = re.search(r"(?m)^\*\*User story (US-[A-Z]+-\d+):\*\* (.+)$", block)
        statement = re.search(r"\*\*Requirement:\*\*\s*\n(.+)", block)
        criteria = re.findall(r"(?m)^\* (.+)$", block.partition("**Acceptance Criteria:**")[2])
        for found, what in ((story, "user story"), (statement, "statement"), (criteria, "acceptance criteria")):
            if not found:
                raise DocumentError(f"{name} has no {what}")
        requirements.append(Requirement(name, int(head[1]), plain(head[3]), plain(statement[1]),
                                        tuple(plain(c) for c in criteria), story[1], plain(story[2])))
    return epics, tuple(requirements)


def read_scenarios(text: str) -> tuple[Scenario, ...]:
    return tuple(Scenario(row[0], row[1], plain(row[2])) for row in _rows(text, "TS-"))


def read_cases(text: str) -> tuple[Case, ...]:
    cases = [_written_case(block) for block in re.split(r"(?m)^(?=## TC-)", text)[1:]]
    for row in _rows(text, "TC-"):
        if len(row) != 7:
            raise DocumentError(f"{row[0]} needs 7 columns, and has {len(row)}")
        test = row[6].strip("`")
        if "/" not in test:  # the older tables name only the file, inside the folder their ids imply
            test = f"tests/{'api' if row[0].startswith('TC-API-') else 'site'}/{test}"
        cases.append(Case(row[0], plain(row[3]), row[1], _scenario_ids(row[2]), row[4], row[5], (test,)))
    ids = [case.id for case in cases]
    repeated = sorted({i for i in ids if ids.count(i) > 1})
    if repeated:
        raise DocumentError(f"described more than once: {', '.join(repeated)}")
    return tuple(cases)


def _written_case(block: str) -> Case:
    block = re.split(r"(?m)^# ", block)[0]
    head = re.match(rf"## ({CASE_ID}): (.+)", block)
    if not head:
        raise DocumentError(f"unreadable test case heading: {block.splitlines()[0]}")
    rows = _rows(block.partition("\n### ")[0], "")
    lines = [line for line in _section(block, "Test Steps").splitlines() if line.strip()]
    lost = [row[0] for row in rows if len(row) != 2] + [line.strip() for line in lines if not re.match(r"\d+\. .", line)]
    if lost:
        raise DocumentError(f"{head[1]} has text the page can't show: {lost[0]}")
    fields = dict(rows)
    steps = [line.partition(". ")[2] for line in lines]
    expected, status = _section(block, "Expected Result"), _section(block, "Status")
    missing = [name for name in ("Requirement ID", "Scenario ID", "Test Type", "Runs against", "Automated by") if not fields.get(name)]
    missing += [name for name, value in (("Test Steps", steps), ("Expected Result", expected), ("Status", status)) if not value]
    if missing:
        raise DocumentError(f"{head[1]} has no {', '.join(missing)}")
    tests = tuple(re.findall(r"`([^`]+)`", fields["Automated by"]))
    if not tests and fields["Automated by"] != "None":
        raise DocumentError(f"{head[1]}: write its tests in backticks, or None")
    return Case(head[1], plain(head[2]), fields["Requirement ID"], _scenario_ids(fields["Scenario ID"]), fields["Test Type"],
                fields["Runs against"], tests, plain(fields.get("Preconditions", "")), plain(fields.get("Test Data", "")),
                tuple(plain(step) for step in steps), plain(expected), _status(status, head[1])[0])


def _status(text: str, name: str) -> tuple[str, str | None]:
    """Split "Fail (BUG-ORANGEHRM-003)" into the status and, for a failure, its defect."""
    status = next((word for word in STATUSES if re.match(rf"{word}\b", text)), None)
    if status is None:
        raise DocumentError(f"{name} has an unknown status: {text}")
    defect = re.search(r"BUG-ORANGEHRM-\d+", text) if status == "Fail" else None
    return status, defect[0] if defect else None


def _scenario_ids(text: str) -> tuple[str, ...]:
    """One test case can cover two scenarios: "TS-A-001 / TS-A-002"."""
    return tuple(name.strip() for name in text.split("/"))


def _case_ids(text: str) -> tuple[str, ...]:
    """Expand "TC-A-001 to TC-A-003, TC-A-007"."""
    ids: list[str] = []
    for part in text.split(","):
        found = re.findall(r"(TC-[A-Z]+-)(\d+)", part)
        if len(found) == 2 and " to " in part and found[0][0] == found[1][0]:
            ids += [f"{found[0][0]}{n:03d}" for n in range(int(found[0][1]), int(found[1][1]) + 1)]
        else:
            ids += ["".join(pair) for pair in found]
    return tuple(ids)


def read_matrix(text: str) -> tuple[Row, ...]:
    rows = []
    for row in _rows(text, "REQ-"):
        if len(row) != 8:
            raise DocumentError(f"the matrix row for {row[0]} needs 8 columns, and has {len(row)}")
        rows.append(Row(row[0], row[4], row[3], _case_ids(row[5]), *_status(row[7], row[4])))
    return tuple(rows)


def read_totals(summary: str, matrix: str) -> Totals:
    counts = {row[0]: int(row[1]) for row in _rows(summary, "") if len(row) == 2 and row[1].isdigit()}
    run = re.search(r"Last full run: (\d{4}-\d\d-\d\d)\..*?(\d+) passed and (\d+) were expected failures", matrix)
    try:
        when = date.fromisoformat(run[1])
        day = f"{when:%B} {when.day}, {when.year}"
        stated = next((row[1] for row in _rows(summary, "Execution Date")), "no date")
        if stated != day:
            raise DocumentError(f"the last run was on {stated} in the execution summary, but on {day} in the matrix")
        return Totals(counts["Total test cases"], counts["Passed"], counts["Failed (known defects)"], counts["Not verified"],
                      int(run[2]), int(run[3]), day)
    except (KeyError, TypeError) as error:
        raise DocumentError("the totals of the last run can't be read from the execution summary and the matrix") from error


def read_defects(text: str, folder: Path) -> tuple[Defect, ...]:
    defects = []
    for row in _rows(text, "[BUG-"):
        link = re.match(r"\[(BUG-ORANGEHRM-\d+)\]\(([^)]+)\)", row[0])
        if not link or len(row) != 7:
            raise DocumentError(f"unreadable line in the defect list: {row[0]}")
        report = _read(folder / link[2])
        expected, actual = (_section(report, name, "##") for name in ("Expected Result", "Actual Result"))
        if not expected or not actual:
            raise DocumentError(f"{link[1]} has no expected or actual result")
        defects.append(Defect(link[1], plain(row[1]), row[2], row[4], row[5], _case_ids(row[6]), folder / link[2],
                              expected, actual))
    return tuple(defects)


def read_knowledge(pages: dict[Path, str]) -> dict[str, Knowledge]:
    found = {}
    for entry in find_entries(pages):
        parts = {name: re.search(rf"\*\*{name}:\*\* (.+)", entry.body) for name in ("Checks", "Limits")}
        if not parts["Checks"]:
            raise DocumentError(f"the knowledge base doesn't say what {entry.test} checks")
        (anchor,) = heading_anchors(f"### {entry.title}\n")
        found[entry.test] = Knowledge(entry.test, plain(entry.title), plain(parts["Checks"][1]),
                                      plain(parts["Limits"][1]) if parts["Limits"] else "", entry.page, anchor)
    return found


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise DocumentError(f"{path.name} can't be read: {error}") from error


def _line_of(path: Path, test: str) -> int:
    return next(node.lineno for node in ast.walk(ast.parse(_read(path)))
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == test)


def load(root: Path) -> Documents:
    """Read every document under ``root``."""
    text = {name: _read(root / name) for name in (REQUIREMENTS, SCENARIOS, CASES, MATRIX, SUMMARY, PLAN, DEFECTS)}
    epics, requirements = read_requirements(text[REQUIREMENTS])
    pages = {path: _read(path) for path in sorted((root / KNOWLEDGE).glob("*.md"))}
    tests = {name: (path.relative_to(root), _line_of(path, name)) for name, path in find_tests(root / "tests").items()}
    return Documents(epics, requirements, read_scenarios(text[SCENARIOS]), read_cases(text[CASES]), read_matrix(text[MATRIX]),
                     read_defects(text[DEFECTS], (root / DEFECTS).parent), read_totals(text[SUMMARY], text[MATRIX]),
                     read_knowledge(pages), tests, text[PLAN])
