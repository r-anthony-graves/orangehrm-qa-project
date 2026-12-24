"""Links stories, requirements, test cases, results and defects, and refuses to build when they disagree."""

from __future__ import annotations

import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

from process_page.documents import Case, DocumentError, Documents

GITHUB = "https://github.com/r-anthony-graves/orangehrm-qa-project/blob/master/"
# Story and test case of each walk-through the page offers by name. The first one opens with the page.
WALKS = (("US-PIM-005", "TC-SITE-019"), ("US-API-003", "TC-API-024"), ("US-SITE-002", "TC-SITE-121"),
         ("US-ERR-001", "TC-ERR-001"))

PASSED, FAILED, NOT_VERIFIED = "Passed", "Failed: known defect", "Not verified"
RESULTS = {"Pass": PASSED, "Fail": FAILED, "Not Verified": NOT_VERIFIED}
PRIORITIES = ("High", "Medium", "Low")
NEEDS = {
    "Any": "The public demo or a local OrangeHRM",
    "Local": "A local OrangeHRM, because it changes data",
    "Local + seed": "A local OrangeHRM with prepared data",
    "Two apps": "Both the original OrangeHRM and OrangeHRM-Python, local and with prepared data",
}


def tracked_files(root: Path) -> set[str]:
    """Files in git, because the page must not link to one that visitors can't open."""
    done = subprocess.run(["git", "ls-files", "-z"], cwd=root, capture_output=True, text=True, encoding="utf-8", check=False)
    if done.returncode:
        raise DocumentError(f"git can't list the project's files: {done.stderr.strip()}")
    return set(done.stdout.split("\0"))


def link(docs: Documents, root: Path, walks: tuple[tuple[str, str], ...] = WALKS) -> dict:
    """The page's data. Raises :class:`DocumentError` listing every problem found."""
    problems = _problems(docs, root, walks)
    if problems:
        raise DocumentError("\n".join(problems))

    defects_of = _defects_by_case(docs)
    rows_of = _rows_by_case(docs)
    cases_of, priorities = defaultdict(list), defaultdict(set)
    for case in docs.cases:
        cases_of[case.requirement].append(case.id)
    for row in docs.rows:
        priorities[row.requirement].add(row.priority)
    story_of = {r.id: r.story_id for r in docs.requirements}

    stories, requirements = [], []
    for r in docs.requirements:
        shared = {"title": r.title, "epic": r.epic, "priority": min(priorities[r.id], key=PRIORITIES.index), "cases": cases_of[r.id],
                  "defects": [d.id for d in docs.defects if d.requirement == r.id]}
        stories.append({"id": r.story_id, "text": r.story, "requirement": r.id, **shared})
        requirements.append({"id": r.id, "statement": r.statement, "criteria": list(r.criteria), "story": r.story_id,
                             "scenarios": [{"id": s.id, "title": s.title} for s in docs.scenarios if s.requirement == r.id], **shared})
    cases = [{
        "id": c.id, "title": c.title, "requirement": c.requirement, "story": story_of[c.requirement], "scenarios": list(c.scenarios),
        "kind": c.kind, "needs": NEEDS[c.runs_against], "preconditions": c.preconditions, "data": c.data, "steps": list(c.steps),
        "expected": c.expected, "result": FAILED if defects_of[c.id] else RESULTS[rows_of[c.id][0].status],
        "defects": defects_of[c.id], "tests": [_test(docs, root, name) for name in c.tests],
    } for c in docs.cases]
    totals = docs.totals
    return {
        "epics": [{"id": n, "title": title, "stories": [r.story_id for r in docs.requirements if r.epic == n]} for n, title in docs.epics.items()],
        "stories": stories, "requirements": requirements, "cases": cases,
        "defects": [{"id": d.id, "title": d.title, "severity": d.severity, "status": d.status, "requirement": d.requirement,
                     "cases": list(d.cases), "expected": d.expected, "actual": d.actual, "url": _address(d.file, root)} for d in docs.defects],
        "walks": [{"story": story, "case": case, "defect": next(iter(defects_of[case]), None)} for story, case in walks],
        "totals": {"stories": len(stories), "cases": totals.cases, "tests": len(docs.tests), "defects": len(docs.defects),
                   "passed": totals.passed, "failed": totals.failed, "notVerified": totals.not_verified,
                   "resultsPassed": totals.results_passed, "expectedFailures": totals.results_expected_failures, "date": totals.run_date},
    }


def _address(path: Path, root: Path) -> str:
    return GITHUB + (path.relative_to(root) if path.is_absolute() else path).as_posix()


def _test(docs: Documents, root: Path, node: str) -> dict:
    name = node.partition("::")[2]
    path, line = docs.tests[name]
    entry = docs.knowledge[name]
    return {"name": name, "url": f"{_address(path, root)}#L{line}", "checks": entry.checks, "limits": "" if re.fullmatch(r"See BUG-[\w-]+\.", entry.limits) else entry.limits,
            "entry": f"{_address(entry.page, root)}#{entry.anchor}"}


def _defects_by_case(docs: Documents) -> dict[str, list[str]]:
    found = defaultdict(list)
    for defect in docs.defects:
        for case in defect.cases:
            found[case].append(defect.id)
    return found


def _rows_by_case(docs: Documents) -> dict[str, list]:
    found = defaultdict(list)
    for row in docs.rows:
        for case in row.cases:
            found[case].append(row)
    return found


def _problems(docs: Documents, root: Path, walks: tuple[tuple[str, str], ...]) -> list[str]:
    requirements, scenarios = {r.id for r in docs.requirements}, {s.id for s in docs.scenarios}
    cases, defects = {c.id: c for c in docs.cases}, {d.id for d in docs.defects}
    problems: list[str] = []

    def must_exist(name: str, known, used_by: str) -> None:
        if name not in known:
            problems.append(f"{used_by} names {name}, which doesn't exist")

    for story, count in Counter(r.story_id for r in docs.requirements).items():
        if count > 1:
            problems.append(f"{story} belongs to {count} requirements")
    for requirement in docs.requirements:
        if requirement.epic not in docs.epics:
            problems.append(f"{requirement.id} is in epic {requirement.epic}, which doesn't exist")
        if not any(c.requirement == requirement.id for c in docs.cases):
            problems.append(f"{requirement.id} has no test case")
        if not any(row.requirement == requirement.id for row in docs.rows):
            problems.append(f"{requirement.id} isn't in the matrix")
    for scenario in docs.scenarios:
        must_exist(scenario.requirement, requirements, scenario.id)
    for row in docs.rows:
        where = f"the matrix row for {row.scenario}"
        must_exist(row.requirement, requirements, where)
        must_exist(row.scenario, scenarios, where)
        if row.priority not in PRIORITIES:
            problems.append(f"{where} has an unknown priority: {row.priority}")
        for case in row.cases:
            must_exist(case, cases, where)
            if case in cases and cases[case].requirement != row.requirement:
                problems.append(f"{where} links {case} to {row.requirement}, but the case says {cases[case].requirement}")
        if row.defect:
            must_exist(row.defect, defects, where)
    for defect in docs.defects:
        must_exist(defect.requirement, requirements, defect.id)
        for case in defect.cases:
            must_exist(case, cases, defect.id)

    files = tracked_files(root)
    linked = {d.file.relative_to(root).as_posix() for d in docs.defects}
    rows_of, defects_of = _rows_by_case(docs), _defects_by_case(docs)
    for case in docs.cases:
        must_exist(case.requirement, requirements, case.id)
        for scenario in case.scenarios:
            must_exist(scenario, scenarios, case.id)
        if case.runs_against not in NEEDS:
            problems.append(f"{case.id} runs against an unknown place: {case.runs_against}")
        for node in case.tests:
            path, _, name = node.partition("::")
            if name not in docs.tests or docs.tests[name][0].as_posix() != path:
                problems.append(f"{case.id} names the test {node}, which doesn't exist")
            elif name not in docs.knowledge:
                problems.append(f"{name} has no knowledge base entry")
            else:
                linked |= {path, docs.knowledge[name].page.relative_to(root).as_posix()}
        problems += _result_problems(case, rows_of[case.id], bool(defects_of[case.id]))
    problems += [f"{path} isn't in git, so visitors couldn't open it" for path in sorted(linked - files)]

    if not problems:  # counting only makes sense once every case has a result
        results = Counter(FAILED if defects_of[c] else RESULTS[rows_of[c][0].status] for c in cases)
        totals = docs.totals
        for name, stated, counted in (("test cases", totals.cases, len(cases)), ("passed", totals.passed, results[PASSED]),
                                      ("failed", totals.failed, results[FAILED]), ("not verified", totals.not_verified, results[NOT_VERIFIED])):
            if stated != counted:
                problems.append(f"the execution summary says {name}: {stated}, but the matrix and defect list give {counted}")
        for story, case in walks:
            if case not in cases or not any(r.story_id == story and r.id == cases[case].requirement for r in docs.requirements):
                problems.append(f"the walk-through {story} to {case} doesn't follow a real link")
    return problems


def _result_problems(case: Case, rows: list, has_defect: bool) -> list[str]:
    if not rows:
        return [f"{case.id} has no result: no matrix row names it"]
    if len({row.status for row in rows}) > 1:
        return [f"{case.id} has different results in the matrix: " + ", ".join(f"{row.status} for {row.scenario}" for row in rows)]
    status = rows[0].status
    problems = []
    if status == "Fail" and not has_defect:
        problems.append(f"{case.id} failed, but no defect names it")
    if status == "Pass" and not case.tests:
        problems.append(f"{case.id} is marked Pass, but no test performs it")
    if case.status is not None and case.status != status:
        problems.append(f"{case.id} says {case.status}, but the matrix says {status}")
    return problems
