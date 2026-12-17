"""What the page shows: every test under its knowledge base name, with its variations and last results."""

from __future__ import annotations

import json
import logging
import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from runner.labels import label
from runner.plugin import plain_id
from scripts.check_knowledge_base import find_entries
from tests.conftest import GROUPS

logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parent.parent
KB_DIR = ROOT / "docs" / "knowledge-base"
JUNIT = ROOT / "artifacts" / "reports" / "junit.xml"
COLLECT_TIMEOUT = 120


class CatalogError(RuntimeError):
    """pytest could not list the tests."""


@dataclass(frozen=True)
class Variation:
    id: str
    label: str
    role: str


@dataclass(frozen=True)
class Test:
    __test__ = False  # not a pytest class

    id: str
    file: str
    name: str
    area: str
    checks: str
    why: str
    api: bool
    variations: list[Variation] = field(default_factory=list)


def collect() -> list[dict]:
    """Ask pytest for the tests. ``addopts`` is emptied so this doesn't overwrite the last HTML report."""
    with tempfile.TemporaryDirectory() as folder:
        target = Path(folder) / "tests.json"
        command = [sys.executable, "-m", "pytest", "--collect-only", "-q", "-o", "addopts=", "-p", "runner.plugin"]
        try:
            done = subprocess.run(command, cwd=ROOT, env={**os.environ, "RUNNER_COLLECT": str(target)}, text=True,
                                  encoding="utf-8", errors="replace", capture_output=True, timeout=COLLECT_TIMEOUT)
        except subprocess.TimeoutExpired as error:
            raise CatalogError(f"pytest took longer than {COLLECT_TIMEOUT} seconds to list the tests") from error
        if done.returncode or not target.exists():
            raise CatalogError("pytest could not list the tests:\n" + (done.stdout + done.stderr)[-3000:])
        return json.loads(target.read_text(encoding="utf-8"))


def build(items: list[dict]) -> dict[str, Test]:
    """Join the collected tests with the knowledge base. A test without an entry is listed under its own name."""
    pages = {path: path.read_text(encoding="utf-8") for path in sorted(KB_DIR.glob("*.md"))}
    entries = {entry.test: entry for entry in find_entries(pages)}
    tests: dict[str, Test] = {}
    for item in items:
        name = item["function"]
        if name not in tests:
            entry = entries.get(name)
            if entry is None:
                logger.warning("%s has no knowledge base entry", name)
            tests[name] = Test(
                id=name, file=item["id"].split("::")[0],
                name=entry.title if entry else name.removeprefix("test_").replace("_", " ").capitalize(),
                area=re.search(r"^# (.+)", pages[entry.page], re.M)[1].strip() if entry else "Not in the knowledge base",
                checks=_section(entry.body, "Checks") if entry else "", api="api" in item["marks"],
                why=_section(entry.body, "Why it matters") if entry else "")
        role = next(group for group in GROUPS if group in item["marks"])
        tests[name].variations.append(Variation(item["id"], label(item["param"]), role))
    return {name: _with_distinct_labels(test) for name, test in tests.items()}


def _with_distinct_labels(test: Test) -> Test:
    """Screens in different modules can share a heading, so name the address too where that happens."""
    counts = Counter(v.label for v in test.variations)
    for index, v in enumerate(test.variations):
        if v.label and counts[v.label] > 1:
            address = re.sub(r"^chromium-?|-?chromium$", "", v.id.partition("[")[2].removesuffix("]"))
            test.variations[index] = Variation(v.id, f"{v.label} ({address})", v.role)
    return test


def _section(body: str, title: str) -> str:
    match = re.search(rf"\*\*{title}:\*\* (.+)", body)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", match[1]) if match else ""
    return text.replace("`", "").replace("**", "").strip()


def last_results(path: Path = JUNIT) -> dict[str, dict]:
    """Results of the most recent run, from pytest's own ``junit.xml``; empty if there isn't a readable one."""
    try:
        cases = list(ET.parse(path).iter("testcase"))
    except (OSError, ET.ParseError) as error:
        logger.info("no earlier results to show: %s", error)
        return {}
    results = {}
    for case in cases:
        problem = next((child for child in case if child.tag in ("failure", "error", "skipped")), None)
        status = "passed"
        if problem is not None:
            status = "failed" if problem.tag != "skipped" else "known" if problem.get("type") == "pytest.xfail" else "skipped"
        test = plain_id(f"{case.get('classname', '').replace('.', '/')}.py::{case.get('name')}")
        results[test] = {"s": status, "t": round(float(case.get("time") or 0), 1),
                         "m": "" if problem is None else (problem.get("message") or "")[:1500]}
    return results
