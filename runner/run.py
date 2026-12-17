"""Starts, follows and stops one pytest run at a time."""

from __future__ import annotations

import json
import logging
import os
import signal
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

from dotenv import dotenv_values

from runner.catalog import ROOT, Test
from tests.conftest import GROUPS
from utils.api_client import LOGIN_PAGE

logger = logging.getLogger(__name__)

DEMO = "https://opensource-demo.orangehrmlive.com"  # same default as the base_url fixture in conftest.py
WORK_DIR = ROOT / "artifacts" / "reports" / "test-runner"


class RunRefused(Exception):
    """The run can't start; the message tells the person why and what to do."""


def target_url() -> str:
    """The OrangeHRM the tests will use, found the same way as ``conftest.py`` does."""
    return os.getenv("BASE_URL") or dotenv_values(ROOT / ".env").get("BASE_URL") or DEMO


def check_target(url: str) -> None:
    try:
        urllib.request.urlopen(url.rstrip("/") + LOGIN_PAGE, timeout=10).close()
    except (urllib.error.URLError, OSError, ValueError) as error:
        raise RunRefused(f"OrangeHRM isn't answering at {url}. Start it, then run the tests again. ({error})") from error


def pytest_arguments(catalog: dict[str, Test], names: list[str], role: str, workers: int) -> list[str]:
    """Build the command's arguments from known names only, never from text the page sent."""
    if role != "all" and role not in GROUPS:
        raise RunRefused(f"Unknown role: {role}")
    in_role = [t.id for t in catalog.values() if role == "all" or any(v.role == role for v in t.variations)]
    chosen = [name for name in in_role if name in set(names)]
    if not chosen or len(chosen) != len(set(names)):
        raise RunRefused("Some of those tests no longer exist. Reload the page and choose again.")
    everything = len(chosen) == len(in_role)
    return [*([] if everything else [f"{catalog[name].file}::{name}" for name in chosen]),
            *([] if role == "all" else ["-m", role]), "-n", str(workers), "--dist", "loadgroup"]


class Runner:
    def __init__(self, catalog: dict[str, Test], last: dict[str, dict], workers: int, work_dir: Path = WORK_DIR) -> None:
        self.catalog, self.last, self.workers = catalog, last, workers
        self.events_file, self.stop_file, self.output_file = (
            work_dir / "events.jsonl", work_dir / "stop", work_dir / "output.txt")
        self._lock = threading.Lock()
        self._process: subprocess.Popen | None = None
        self._run: dict = {"id": 0, "status": "idle", "planned": [], "message": ""}

    @property
    def active(self) -> bool:
        return self._run["status"] in ("running", "stopping")

    def start(self, names: list[str], role: str) -> None:
        arguments = pytest_arguments(self.catalog, names, role, self.workers)
        check_target(target_url())
        planned = [v.id for name in names for v in self.catalog[name].variations if role in ("all", v.role)]
        self._launch([sys.executable, "-m", "pytest", "-p", "runner.plugin", *arguments], planned)

    def _launch(self, command: list[str], planned: list[str], cwd: Path = ROOT) -> None:
        with self._lock:
            if self.active:
                raise RunRefused("A run is already in progress.")
            self.events_file.parent.mkdir(parents=True, exist_ok=True)
            self.events_file.write_text("", encoding="utf-8")
            self.stop_file.unlink(missing_ok=True)
            env = {**os.environ, "RUNNER_EVENTS": str(self.events_file), "RUNNER_STOP": str(self.stop_file),
                   "PYTHONIOENCODING": "utf-8"}
            # Its own process group: Ctrl+C in this window must not cut tests off before they clean up.
            group = ({"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt"
                     else {"start_new_session": True})
            with self.output_file.open("wb") as output:
                self._process = subprocess.Popen(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=output,
                                                 stderr=subprocess.STDOUT, **group)
            self._run = {"id": time.time_ns() // 1_000_000, "status": "running", "planned": planned, "message": ""}
        logger.info("started pytest (process %s) for %d results", self._process.pid, len(planned))
        threading.Thread(target=self._wait, args=(self._process,), daemon=True).start()

    def _wait(self, process: subprocess.Popen) -> None:
        code = process.wait()
        results = {e["id"]: {k: e[k] for k in "stm"} for e in self._events() if e["e"] == "result"}
        with self._lock:
            for test in self._run["planned"]:
                self.last.pop(test, None)
            self.last.update(results)
            if self._run["status"] == "stopping":
                self._run["status"] = "stopped"
            elif code in (0, 1):  # 1: some tests failed, which is a normal, complete run
                self._run["status"] = "finished"
            else:
                tail = self.output_file.read_text(encoding="utf-8", errors="replace")[-2500:]
                self._run.update(status="broken", message=f"pytest ended early (exit code {code}).\n{tail}")
        logger.info("pytest ended with exit code %s after %d results", code, len(results))

    def stop(self, force: bool = False) -> None:
        """Let running tests finish and clean up, or with ``force`` end pytest and its browsers at once."""
        with self._lock:
            if not self.active or self._process is None:
                return
            self._run["status"] = "stopping"
            self.stop_file.touch()
            if not force or self._process.poll() is not None:
                return
            logger.warning("ending process %s at once; tests may leave data behind", self._process.pid)
            if os.name == "nt":
                subprocess.run(["taskkill", "/PID", str(self._process.pid), "/T", "/F"], capture_output=True, check=False)
            else:
                os.killpg(self._process.pid, signal.SIGKILL)

    def wait(self) -> None:
        while self.active:
            time.sleep(0.2)

    def state(self, run_id: int, after: int) -> dict:
        """The current run, with the events the page hasn't seen yet."""
        with self._lock:
            run = dict(self._run)
        if run["id"] != run_id:
            after = 0
        events = self._events() if run["id"] else []
        return {"run": run, "events": events[after:], "next": len(events)}

    def _events(self) -> list[dict]:
        text = self.events_file.read_text(encoding="utf-8")
        return [json.loads(line) for line in text[:text.rfind("\n") + 1].splitlines()]  # ignore a half-written line
