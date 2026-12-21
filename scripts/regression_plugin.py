"""pytest plugin for scripts/regression.py: write each test's final outcome and its retries to JSON.

JUnit XML keeps only the final result, so a test that failed and then passed on a rerun
(pytest-rerunfailures) looks healthy there. This keeps the reruns, which is how flaky tests show.

Loaded with ``-p scripts.regression_plugin``; writes to the path in REGRESSION_RESULTS. Under
pytest-xdist the workers' reports reach the controller, which writes the file.
"""

from __future__ import annotations

import json
import os
import time

_results: dict[str, dict] = {}


def _record(nodeid: str) -> dict:
    return _results.setdefault(nodeid, {"outcome": None, "reruns": 0, "duration": 0.0, "message": None})


def _message(report) -> str | None:
    text = getattr(report, "longreprtext", "") or ""
    lines = [line for line in text.strip().splitlines() if line.strip()]
    for line in reversed(lines):  # the "E   ..." line nearest the end says what went wrong
        if line.lstrip().startswith("E "):
            return line.strip()[:300]
    return lines[-1].strip()[:300] if lines else None


def pytest_runtest_logreport(report) -> None:
    entry = _record(report.nodeid)
    entry["duration"] += getattr(report, "duration", 0.0) or 0.0
    if report.outcome == "rerun":
        entry["reruns"] += 1
        entry["outcome"] = None  # the next attempt decides
        return
    wasxfail = hasattr(report, "wasxfail")
    if report.when == "setup":
        if report.failed:
            entry.update(outcome="error", message=_message(report))
        elif report.skipped:
            entry.update(outcome="xfailed" if wasxfail else "skipped", message=_message(report))
    elif report.when == "call":
        if report.passed:
            entry["outcome"] = "xpassed" if wasxfail else "passed"
        elif report.failed:
            entry.update(outcome="failed", message=_message(report))
        elif report.skipped:
            entry.update(outcome="xfailed" if wasxfail else "skipped", message=_message(report))
    elif report.when == "teardown" and report.failed and entry["outcome"] in (None, "passed"):
        entry.update(outcome="error", message=_message(report))


def pytest_sessionfinish(session, exitstatus) -> None:
    if hasattr(session.config, "workerinput"):  # an xdist worker: the controller writes the file
        return
    path = os.environ.get("REGRESSION_RESULTS")
    if not path:
        return
    with open(path, "w", encoding="utf-8") as handle:
        json.dump({"finished": time.strftime("%Y-%m-%dT%H:%M:%S"), "exitstatus": int(exitstatus),
                   "tests": _results}, handle, indent=1, sort_keys=True)
