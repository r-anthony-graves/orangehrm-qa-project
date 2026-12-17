"""pytest plugin the test runner loads (``-p runner.plugin``) to list tests and follow a run.

Inactive unless one of these environment variables is set, so it never affects an ordinary run:

* ``RUNNER_COLLECT``  write every collected test to this JSON file
* ``RUNNER_EVENTS``   append one JSON line per start, retry and result to this file
* ``RUNNER_STOP``     once this file exists, start no more tests; running ones finish and clean up
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

import pytest

MESSAGE_LIMIT = 1500
_parts: dict[str, dict] = {}  # what is known so far about each test that hasn't finished


def plain_id(nodeid: str) -> str:
    """The test's id without the ``@group`` that pytest-xdist adds with ``--dist loadgroup``."""
    return re.sub(r"@\w+$", "", nodeid)


def pytest_collection_finish(session: pytest.Session) -> None:
    target = os.getenv("RUNNER_COLLECT")
    if target:
        items = [{"id": plain_id(i.nodeid), "function": i.originalname, "marks": sorted({m.name for m in i.iter_markers()}),
                  "param": i.callspec.id if hasattr(i, "callspec") else ""} for i in session.items]
        Path(target).write_text(json.dumps(items), encoding="utf-8")


@pytest.hookimpl(tryfirst=True)
def pytest_runtest_protocol() -> bool | None:
    stop = os.getenv("RUNNER_STOP")
    return True if stop and os.path.exists(stop) else None  # True: handled, so pytest moves on without running it


def pytest_runtest_logstart(nodeid: str) -> None:
    _parts.setdefault(plain_id(nodeid), {"s": "passed", "t": 0.0, "m": ""})
    _write({"e": "start", "id": plain_id(nodeid)})


def pytest_runtest_logreport(report: pytest.TestReport) -> None:
    test = plain_id(report.nodeid)
    part = _parts.setdefault(test, {"s": "passed", "t": 0.0, "m": ""})
    part["t"] += getattr(report, "duration", 0.0)
    if report.outcome == "rerun":
        _parts.pop(test)
        _write({"e": "retry", "id": test, "m": _message(report)})
        return
    if report.failed:
        part.update(s="failed", m=_message(report))
    elif report.skipped and part["s"] == "passed":
        known = hasattr(report, "wasxfail")
        part.update(s="known" if known else "skipped", m=report.wasxfail if known else _message(report))
    if report.when not in ("setup", "call"):  # teardown, or "???" when a worker process crashed
        _parts.pop(test)
        _write({"e": "result", "id": test, "s": part["s"], "t": round(part["t"], 1), "m": part["m"]})


def _message(report: pytest.TestReport) -> str:
    if isinstance(report.longrepr, tuple):  # a skip: (file, line, reason)
        return str(report.longrepr[2]).removeprefix("Skipped: ")[:MESSAGE_LIMIT]
    crash = getattr(report.longrepr, "reprcrash", None)
    return str(crash.message if crash else report.longrepr or "")[:MESSAGE_LIMIT]


def _write(event: dict) -> None:
    target = os.getenv("RUNNER_EVENTS")
    if target and "PYTEST_XDIST_WORKER" not in os.environ:  # workers report to the main process, which writes
        with open(target, "a", encoding="utf-8") as handle:
            handle.write(json.dumps(event) + "\n")
