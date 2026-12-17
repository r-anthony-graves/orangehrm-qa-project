"""Tests for the test runner itself. They need neither OrangeHRM nor a browser.

Run them with ``python -m pytest runner -o addopts=``; ``pytest.ini`` leaves them out of the OrangeHRM suite.
"""

from __future__ import annotations

import http.client
import json
import sys
import threading
import time
from pathlib import Path
from typing import Iterator

import pytest

from runner import run as run_module
from runner.catalog import ROOT, Test, Variation, last_results
from runner.labels import label
from runner.run import Runner, RunRefused, pytest_arguments
from runner.server import Server

CATALOG = {name: Test(name, f"tests/{name}.py", name, "Area", "", "", False,
                      [Variation(f"tests/{name}.py::{name}[{r}]", r, r) for r in roles])
           for name, roles in {"test_a": ["employee", "supervisor"], "test_b": ["employee"], "test_c": ["signed_out"]}.items()}

SAMPLE = '''
import time, pytest
from pathlib import Path
def test_ok(): pass
def test_bad(): assert 1 == 2, "one is not two"
def test_skip(): pytest.skip("not here")
@pytest.mark.xfail(reason="BUG-1: broken", strict=True)
def test_known(): assert False
@pytest.mark.xfail(reason="BUG-2: fixed", strict=True)
def test_known_but_fixed(): pass
def test_flaky():
    seen = Path("seen"); first = not seen.exists(); seen.touch()
    assert not first, "first try"
@pytest.fixture
def broken_cleanup():
    yield
    raise RuntimeError("cleanup failed")
def test_cleanup(broken_cleanup): pass
@pytest.mark.xdist_group("one")
def test_grouped(): pass
'''
SLOW = '''
import time, pytest
from pathlib import Path
@pytest.fixture
def record(request):
    yield
    Path(f"cleaned-{request.node.callspec.id}").touch()
@pytest.mark.parametrize("n", range(30))
def test_slow(record, n): time.sleep(1)
'''


def wait_until(condition, seconds: float = 40) -> None:
    deadline = time.monotonic() + seconds
    while not condition():
        assert time.monotonic() < deadline, "timed out"
        time.sleep(0.05)


def launch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, code: str, *options: str) -> Runner:
    (tmp_path / "pytest.ini").write_text("[pytest]\n")
    (tmp_path / "test_sample.py").write_text(code)
    monkeypatch.setenv("PYTHONPATH", str(ROOT))
    runner = Runner({}, {}, 2, tmp_path / "work")
    runner._launch([sys.executable, "-m", "pytest", "-p", "runner.plugin", *options], [], cwd=tmp_path)
    return runner


@pytest.mark.parametrize("options", [(), ("-n", "2", "--dist", "loadgroup")], ids=["one-at-a-time", "parallel"])
def test_every_outcome_is_reported(tmp_path, monkeypatch, options):
    runner = launch(tmp_path, monkeypatch, SAMPLE, "--reruns", "1", *options)
    runner.wait()
    assert runner.state(0, 0)["run"]["status"] == "finished"
    got = {test.split("::")[1]: result for test, result in runner.last.items()}
    assert {name: result["s"] for name, result in got.items()} == {
        "test_ok": "passed", "test_bad": "failed", "test_skip": "skipped", "test_known": "known", "test_flaky": "passed",
        "test_known_but_fixed": "failed", "test_cleanup": "failed", "test_grouped": "passed"}
    assert "one is not two" in got["test_bad"]["m"]
    assert got["test_skip"]["m"] == "not here"
    assert got["test_known"]["m"] == "BUG-1: broken"
    assert "cleanup failed" in got["test_cleanup"]["m"]
    retried = [e["id"].split("::")[1] for e in runner.state(0, 0)["events"] if e["e"] == "retry"]
    assert "test_flaky" in retried and "test_ok" not in retried


def test_stop_lets_running_tests_clean_up_and_starts_no_more(tmp_path, monkeypatch):
    runner = launch(tmp_path, monkeypatch, SLOW, "-n", "2")
    wait_until(lambda: runner.last or any(e["e"] == "result" for e in runner.state(0, 0)["events"]))
    runner.stop()
    runner.wait()
    started = {e["id"] for e in runner.state(0, 0)["events"] if e["e"] == "start"}
    assert runner.state(0, 0)["run"]["status"] == "stopped"
    assert 0 < len(started) < 30
    assert set(runner.last) == started, "every started test should have finished"
    assert len(list(tmp_path.glob("cleaned-*"))) == len(started)


def test_end_now_ends_the_run_at_once(tmp_path, monkeypatch):
    runner = launch(tmp_path, monkeypatch, SLOW.replace("sleep(1)", "sleep(60)"), "-n", "2")
    wait_until(lambda: any(e["e"] == "start" for e in runner.state(0, 0)["events"]))
    runner.stop()
    runner.stop(force=True)
    wait_until(lambda: not runner.active, 15)
    assert runner.state(0, 0)["run"]["status"] == "stopped"


def test_a_run_that_cannot_start_says_why(tmp_path, monkeypatch):
    runner = launch(tmp_path, monkeypatch, "import does_not_exist")
    runner.wait()
    run = runner.state(0, 0)["run"]
    assert run["status"] == "broken" and "does_not_exist" in run["message"]


def test_only_one_run_at_a_time(tmp_path, monkeypatch):
    runner = launch(tmp_path, monkeypatch, SLOW, "-n", "2")
    with pytest.raises(RunRefused, match="already in progress"):
        runner._launch([sys.executable, "-c", ""], [])
    runner.stop(force=True)
    runner.wait()


@pytest.mark.parametrize("names, role, expected", [
    (["test_a", "test_b", "test_c"], "all", []),
    (["test_a", "test_b"], "employee", ["-m", "employee"]),
    (["test_b"], "all", ["tests/test_b.py::test_b"]),
    (["test_a"], "employee", ["tests/test_a.py::test_a", "-m", "employee"]),
])
def test_arguments(names, role, expected):
    assert pytest_arguments(CATALOG, names, role, 4) == [*expected, "-n", "4", "--dist", "loadgroup"]


@pytest.mark.parametrize("names, role", [
    ([], "all"), (["--co"], "all"), (["test_b", "x; calc"], "all"), (["test_c"], "employee"), (["test_a"], "employee or api")])
def test_anything_unknown_is_refused(names, role):
    with pytest.raises(RunRefused):
        pytest_arguments(CATALOG, names, role, 4)


@pytest.mark.parametrize("param, expected", [
    ("chromium", ""), ("chromium-job-title", "Job title"), ("chromium-admin/viewJobTitleList", "Job Titles"),
    ("seed.ess1-admin/users-403", "Employee: user accounts, refused"),
    ("chromium-viewQualifications-1-Level", "Education"), ("chromium-Leave List-leave/viewLeaveList", "Leave List"),
    ("chromium-brand_new-thing", "Brand new thing")])
def test_labels(param, expected):
    assert label(param) == expected


def test_missing_or_damaged_results_are_ignored(tmp_path):
    assert last_results(tmp_path / "none.xml") == {}
    (tmp_path / "half.xml").write_text("<testsuites><test")
    assert last_results(tmp_path / "half.xml") == {}


@pytest.fixture
def server(tmp_path: Path) -> Iterator[Server]:
    instance = Server(0, Runner(CATALOG, {}, 4, tmp_path))
    threading.Thread(target=instance.serve_forever, daemon=True).start()
    yield instance
    instance.shutdown()
    instance.server_close()


def request(server: Server, method: str, path: str, body: object = None, **headers: str) -> tuple[int, str]:
    connection = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=10)
    connection.request(method, path, None if body is None else json.dumps(body),
                       {name.replace("_", "-"): value for name, value in headers.items()})
    response = connection.getresponse()
    return response.status, response.read().decode()


def test_page_holds_the_tests_and_no_placeholders(server):
    status, page = request(server, "GET", "/")
    assert status == 200 and "test_a" in page and "__DATA__" not in page and "__NONCE__" not in page


def test_page_links_to_how_the_testing_was_done(server):
    link = '<a href="https://r-anthony-graves.github.io/orangehrm-qa-project/" target="_blank" rel="noopener">How this was tested</a>'
    assert link in request(server, "GET", "/")[1]


def test_other_sites_and_old_pages_cannot_start_a_run(server, monkeypatch):
    monkeypatch.setattr(Runner, "start", lambda *_: pytest.fail("a run was started"))
    body = {"tests": ["test_b"], "role": "all"}
    assert request(server, "POST", "/api/run", body)[0] == 403
    assert request(server, "POST", "/api/run", body, X_Runner_Token="wrong")[0] == 403
    assert request(server, "POST", "/api/run", body, X_Runner_Token=server.token, Host="evil.example")[0] == 403
    assert request(server, "GET", "/", Host="evil.example:80")[0] == 403


@pytest.mark.parametrize("body", [[], {}, {"tests": "test_b", "role": "all"}, {"tests": [1], "role": "all"}, {"tests": ["test_b"], "role": 1}])
def test_bad_requests_are_refused(server, body):
    assert request(server, "POST", "/api/run", body, X_Runner_Token=server.token)[0] == 400


def test_run_is_refused_when_orangehrm_is_off(server, monkeypatch):
    monkeypatch.setattr(run_module, "target_url", lambda: "http://127.0.0.1:9")
    status, answer = request(server, "POST", "/api/run", {"tests": ["test_b"], "role": "all"}, X_Runner_Token=server.token)
    assert status == 409 and "isn't answering" in answer
