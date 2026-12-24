"""Regression runs: the same suite, from the same starting point, compared with the last good run.

    python scripts/regression.py run port --app-dir ../OrangeHRM-Python   # fresh install, seed, run, stop
    python scripts/regression.py run php --php-snapshot ref.sql           # restore the PHP database, then run
    python scripts/regression.py run url --url http://127.0.0.1:8080      # a running instance, as it is
    python scripts/regression.py run port -m smoke                        # a marker subset
    python scripts/regression.py run port --accept                        # and make this run the baseline
    python scripts/regression.py compare RUN_A.json RUN_B.json            # e.g. the PHP run against the port run
    python scripts/regression.py snapshot-php ref.sql                     # save the PHP database to restore later

Each run is saved under artifacts/history/<target>/ as <stamp>.json (every test's outcome and reruns),
<stamp>.md (the summary below) and <stamp>/ (pytest's HTML report, JUnit XML and log). It is compared
with that target's baseline.json, or else with the target's previous run of the same tests
(markers and arguments after --; retry options such as --reruns 0 do not count):

- new failures: passed (or failed as expected) in the baseline, fail now. These are the regressions.
- fixed: failed in the baseline, pass now.
- flaky: passed only after a rerun (pytest-rerunfailures hides these in the normal report).
- now skipped / missing: tests that stopped running, which can hide a regression.

Exit status: 0 no new failures, 1 new failures (or, without a baseline, any failure), 2 the run
could not be set up. Standard library only; run it with the suite's own Python.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HISTORY = ROOT / "artifacts" / "history"
GOOD = {"passed", "xfailed"}
BAD = {"failed", "error", "xpassed"}


class SetupError(Exception):
    """The target could not be prepared; nothing was run."""


# --- helpers ----------------------------------------------------------------------------------------------
def say(message: str) -> None:
    print(f"[regression {datetime.now():%H:%M:%S}] {message}", flush=True)


def git_commit(directory: Path) -> str | None:
    try:
        commit = subprocess.run(["git", "-C", str(directory), "rev-parse", "--short", "HEAD"],
                                capture_output=True, text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(directory), "status", "--porcelain"],
                               capture_output=True, text=True, check=True).stdout.strip()
        return commit + ("+changes" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return None


def port_in_use(port: int) -> bool:
    with socket.socket() as probe:
        probe.settimeout(1)
        return probe.connect_ex(("127.0.0.1", port)) == 0


def wait_for(url: str, seconds: int = 60) -> None:
    deadline = time.time() + seconds
    while time.time() < deadline:
        try:
            urllib.request.urlopen(url + "/web/index.php/auth/login", timeout=5).read()
            return
        except OSError:
            time.sleep(0.5)
    raise SetupError(f"{url} did not answer within {seconds}s")


def app_python(app_dir: Path) -> Path:
    for candidate in (app_dir / ".venv" / "bin" / "python", app_dir / ".venv" / "Scripts" / "python.exe"):
        if candidate.exists():
            return candidate
    raise SetupError(f"no virtual environment in {app_dir} (.venv)")


def container_tool(preferred: str | None) -> str:
    for tool in ([preferred] if preferred else ["podman", "docker"]):
        if shutil.which(tool):
            return tool
    raise SetupError("neither podman nor docker is available")


def mariadb(args: argparse.Namespace, sql_args: str) -> list[str]:
    """A command that runs the mariadb client inside the reference's database container."""
    return [container_tool(args.container_tool), "exec", "-i", args.php_db_container, "sh", "-c",
            f'{sql_args} -uroot -p"$MARIADB_ROOT_PASSWORD" {args.php_db_name}']


# --- targets ----------------------------------------------------------------------------------------------
class PortTarget:
    """OrangeHRM-Python: a fresh database in a temporary folder, served for the run and stopped after."""
    name = "port"

    def __init__(self, args: argparse.Namespace):
        self.args = args
        self.app_dir = Path(args.app_dir).resolve()
        self.url = f"http://127.0.0.1:{args.port}"
        self.server: subprocess.Popen | None = None
        self.workdir = Path(tempfile.mkdtemp(prefix="orangehrm-regression-"))

    def describe(self) -> dict:
        return {"app": "OrangeHRM-Python", "app_dir": str(self.app_dir), "app_commit": git_commit(self.app_dir)}

    def prepare(self, run_dir: Path) -> None:
        python = app_python(self.app_dir)
        if port_in_use(self.args.port):
            raise SetupError(f"port {self.args.port} is already in use; pick another with --port")
        env = {**os.environ, "ORANGEHRM_DB": str(self.workdir / "orangehrm.sqlite3"),
               "ORANGEHRM_CRYPTO_KEY_DIR": str(self.workdir / "cryptokeys"),
               "ORANGEHRM_ADMIN_PASSWORD": self.args.admin_password}
        install = [str(python), "-m", "orangehrm", "install", "--admin-username", self.args.admin_user]
        if self.args.encrypt:
            install.append("--encrypt")
        say(f"fresh install in {self.workdir}")
        result = subprocess.run(install, cwd=self.app_dir, env=env, capture_output=True, text=True)
        if result.returncode:
            raise SetupError(f"install failed: {result.stderr.strip() or result.stdout.strip()}")
        log = open(run_dir / "server.log", "w")
        self.server = subprocess.Popen([str(python), "-m", "orangehrm", "serve", "--port", str(self.args.port)],
                                       cwd=self.app_dir, env=env, stdout=log, stderr=subprocess.STDOUT)
        say(f"server started on {self.url} (pid {self.server.pid})")
        wait_for(self.url)

    def finish(self) -> None:
        if self.server is not None:
            self.server.terminate()
            try:
                self.server.wait(timeout=20)
            except subprocess.TimeoutExpired:
                self.server.kill()
            say("server stopped")
        shutil.rmtree(self.workdir, ignore_errors=True)


class PhpTarget:
    """The PHP OrangeHRM in containers, optionally reset from a database snapshot first.

    The suite runs in the server's timezone: otherwise, in the hours when the server's date is already
    tomorrow, the browser asks for this week's timesheet and the server has none. The zone is read from PHP
    in the app container (--php-app-container) unless --php-tz names it. A reference built with
    scripts/php_reference.py uses this machine's zone, so nothing changes.
    """
    name = "php"

    def __init__(self, args: argparse.Namespace):
        self.args = args
        self.url = args.url or "http://127.0.0.1:8181"
        self.tz = args.php_tz or self.server_timezone()

    def server_timezone(self) -> str:
        command = [container_tool(self.args.container_tool), "exec", self.args.php_app_container,
                   "php", "-r", "echo date_default_timezone_get();"]
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode or not result.stdout.strip():
            raise SetupError(f"can't read PHP's time zone from {self.args.php_app_container}; "
                             "name the container with --php-app-container or the zone with --php-tz")
        return result.stdout.strip()

    def describe(self) -> dict:
        return {"app": "OrangeHRM (PHP)", "snapshot": self.args.php_snapshot, "timezone": self.tz}

    def prepare(self, run_dir: Path) -> None:
        if self.args.php_snapshot:
            snapshot = Path(self.args.php_snapshot)
            if not snapshot.is_file():
                raise SetupError(f"no snapshot at {snapshot}; make one with: snapshot-php {snapshot}")
            say(f"restoring the PHP database from {snapshot}")
            with open(snapshot, "rb") as dump:
                result = subprocess.run(mariadb(self.args, "mariadb"), stdin=dump, capture_output=True)
            if result.returncode:
                raise SetupError(f"restore failed: {result.stderr.decode(errors='replace').strip()}")
        wait_for(self.url)

    def finish(self) -> None:
        pass


class UrlTarget:
    """Any running OrangeHRM, used as it is."""
    name = "url"

    def __init__(self, args: argparse.Namespace):
        if not args.url:
            raise SetupError("the url target needs --url")
        self.args = args
        self.url = args.url.rstrip("/")

    def describe(self) -> dict:
        return {"app": "OrangeHRM at " + self.url}

    def prepare(self, run_dir: Path) -> None:
        wait_for(self.url)

    def finish(self) -> None:
        pass


# --- running ----------------------------------------------------------------------------------------------
def suite_env(target, args: argparse.Namespace, results: Path) -> dict:
    timezone = {"TZ": target.tz} if getattr(target, "tz", None) else {}
    # A/B parity (tests/parity) compares the app under test with a second app: the port against PHP, or PHP against the port.
    parity = {}
    if getattr(args, "php_url", None) and target.name == "port":
        parity = {"PARITY_PHP_URL": args.php_url, "PARITY_PY_URL": target.url}
    return {**os.environ, **timezone, **parity, "BASE_URL": target.url, "ORANGEHRM_USERNAME": args.admin_user,
            "ORANGEHRM_PASSWORD": args.admin_password, "REGRESSION_RESULTS": str(results)}


def seed(target, args: argparse.Namespace, run_dir: Path) -> None:
    say("seeding (scripts/seed_local_data.py)")
    with open(run_dir / "seed.log", "w") as log:
        result = subprocess.run([sys.executable, "scripts/seed_local_data.py"], cwd=ROOT,
                                env=suite_env(target, args, run_dir / "unused.json"), stdout=log,
                                stderr=subprocess.STDOUT)
    if result.returncode:
        raise SetupError(f"seeding failed; see {run_dir / 'seed.log'}")


def run_suite(target, args: argparse.Namespace, run_dir: Path, results: Path) -> int:
    command = [sys.executable, "-m", "pytest", "-p", "scripts.regression_plugin",
               f"--html={run_dir / 'report.html'}", f"--junitxml={run_dir / 'junit.xml'}",
               "--output", str(run_dir / "test-results")]
    if args.workers > 1:
        command += ["-n", str(args.workers), "--dist", "loadgroup"]
    if args.marker:
        command += ["-m", args.marker]
    command += args.pytest_args
    say(f"running: pytest {shlex.join(command[3:])}")
    log_path = run_dir / "pytest.log"
    with open(log_path, "w") as log:
        process = subprocess.Popen(command, cwd=ROOT, env=suite_env(target, args, results), stdout=log,
                                   stderr=subprocess.STDOUT)
        last = time.time()
        while process.poll() is None:
            time.sleep(2)
            if time.time() - last >= args.progress:
                last = time.time()
                say(f"... {progress(log_path)}")
    return process.returncode


def progress(log_path: Path) -> str:
    text = log_path.read_text(errors="replace")
    percent = text.rsplit("%]", 1)[0][-4:].strip(" [") if "%]" in text else "0"
    return f"{percent}% done, {text.count(' PASSED ')} passed, {text.count(' FAILED ')} failed so far"


# --- comparing --------------------------------------------------------------------------------------------
def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


# pytest-rerunfailures options: they change how failures are retried, not which tests run.
RETRY_OPTIONS = ("--reruns", "--reruns-delay", "--only-rerun", "--rerun-except")


def without_retry_options(args: list[str]) -> list[str]:
    kept, skip = [], False
    for arg in args:
        if skip:
            skip = False
        elif arg in RETRY_OPTIONS:
            skip = True  # its value is the next argument
        elif not arg.startswith(tuple(option + "=" for option in RETRY_OPTIONS)):
            kept.append(arg)
    return kept


def selection(marker: str | None, pytest_args: list[str]) -> str:
    """Which tests a run chose: its markers and the arguments after --, less the retry options.

    Empty for the whole suite, so a run with -- --reruns 0 is compared with the whole-suite baseline.
    """
    return shlex.join((["-m", marker] if marker else []) + without_retry_options(list(pytest_args)))


def run_selection(run: dict) -> str:
    meta = run.get("meta", {})
    if "selection" not in meta:  # runs saved before selection was kept
        return selection(meta.get("marker"), [])
    return shlex.join(without_retry_options(shlex.split(meta["selection"])))  # runs saved with retry options in it


def baseline_name(chosen: str) -> str:
    """baseline.json for the whole suite, baseline-<selection>.json otherwise (baseline-smoke.json for -m smoke)."""
    if not chosen:
        return "baseline.json"
    words = shlex.split(chosen)
    if words[:2] and words[0] == "-m" and len(words) == 2:  # markers only: a readable name
        words = words[1:]
    slug = "".join(c if c.isalnum() else "-" for c in " ".join(words).lower()).strip("-")
    while "--" in slug:
        slug = slug.replace("--", "-")
    if len(slug) > 60:
        slug = slug[:50].rstrip("-") + "-" + hashlib.sha1(chosen.encode()).hexdigest()[:8]
    return f"baseline-{slug}.json"


def find_baseline(target_dir: Path, current: Path, chosen: str) -> Path | None:
    """The target's baseline for the same selection, or else its previous run of the same selection.

    A run of one file is never compared with the whole suite: everything else would show as missing.
    """
    pinned = target_dir / baseline_name(chosen)
    if pinned.is_file() and run_selection(load(pinned)) == chosen:
        return pinned
    earlier = sorted(p for p in target_dir.glob("*.json") if not p.name.startswith("baseline") and p.name < current.name)
    for candidate in reversed(earlier):
        if run_selection(load(candidate)) == chosen:
            return candidate
    return None


def compare(base: dict | None, current: dict) -> dict:
    now = current["tests"]
    before = base["tests"] if base else {}
    outcome = lambda tests, test: (tests.get(test) or {}).get("outcome")  # noqa: E731
    lists = {"new failures": [], "fixed": [], "still failing": [], "flaky": [], "now skipped": [],
             "new tests": [], "missing": []}
    for test in sorted(now):
        was, now_outcome = outcome(before, test), outcome(now, test)
        if now[test].get("reruns") and now_outcome in GOOD:
            lists["flaky"].append(test)
        if was is None:
            lists["new tests"].append(test)
            if base and now_outcome in BAD:
                lists["new failures"].append(test)
        elif now_outcome in BAD:
            lists["still failing" if was in BAD else "new failures"].append(test)
        elif was in BAD and now_outcome in GOOD:
            lists["fixed"].append(test)
        elif was in GOOD and now_outcome == "skipped":
            lists["now skipped"].append(test)
    if base:
        lists["missing"] = sorted(set(before) - set(now))
    else:
        lists["still failing"] = sorted(t for t in now if outcome(now, t) in BAD)
        lists["new tests"] = []
    return lists


def counts(run: dict) -> str:
    tally: dict[str, int] = {}
    for result in run["tests"].values():
        tally[result.get("outcome") or "unknown"] = tally.get(result.get("outcome") or "unknown", 0) + 1
    return ", ".join(f"{n} {name}" for name, n in sorted(tally.items(), key=lambda item: -item[1]))


def summary(current: dict, base: dict | None, base_name: str | None, lists: dict) -> str:
    meta = current["meta"]
    lines = [f"# Regression run {meta['stamp']} ({meta['target']})", "",
             f"- Target: {meta.get('app')} at {meta['url']}" + (f", commit {meta['app_commit']}" if meta.get("app_commit") else ""),
             f"- Suite: commit {meta.get('qa_commit')}, tests: {run_selection(current) or 'all'}, "
             f"{meta['workers']} workers, {meta['minutes']} min",
             f"- Results: {counts(current)}",
             f"- Baseline: {base_name} ({counts(base)})" if base else "- Baseline: none yet (this run is the first)", ""]
    labels = {"new failures": "New failures (regressions)", "fixed": "Fixed", "flaky": "Flaky (passed on a rerun)",
              "still failing": "Still failing" if base else "Failing", "now skipped": "Now skipped",
              "missing": "Missing (in the baseline, not run now)", "new tests": "New tests"}
    for key, title in labels.items():
        items = lists[key]
        lines.append(f"## {title}: {len(items)}")
        for test in items[:60]:
            result = current["tests"].get(test) or {}
            detail = []
            if result.get("reruns"):
                detail.append(f"{result['reruns']} rerun(s)")
            if result.get("outcome") in BAD and result.get("message"):
                detail.append(result["message"])
            lines.append(f"- `{test}`" + (f": {'; '.join(detail)}" if detail else ""))
        if len(items) > 60:
            lines.append(f"- ... and {len(items) - 60} more")
        lines.append("")
    return "\n".join(lines)


# --- commands ---------------------------------------------------------------------------------------------
def cmd_run(args: argparse.Namespace) -> int:
    targets = {"port": PortTarget, "php": PhpTarget, "url": UrlTarget}
    try:
        target = targets[args.target](args)
    except SetupError as error:
        say(f"cannot start: {error}")
        return 2
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S") + (f"-{args.label}" if args.label else "")
    target_dir = HISTORY / target.name
    run_dir = target_dir / stamp
    run_dir.mkdir(parents=True, exist_ok=True)
    results = target_dir / f"{stamp}.json"
    started = time.time()
    try:
        target.prepare(run_dir)
        if not args.no_seed:
            seed(target, args, run_dir)
        exit_status = run_suite(target, args, run_dir, results.with_suffix(".raw.json"))
    except SetupError as error:
        say(f"setup failed: {error}")
        return 2
    except KeyboardInterrupt:
        say("interrupted")
        return 2
    finally:
        target.finish()
    raw_path = results.with_suffix(".raw.json")
    if not raw_path.is_file():
        say(f"pytest wrote no results (exit {exit_status}); see {run_dir / 'pytest.log'}")
        return 2
    current = load(raw_path)
    raw_path.unlink()
    chosen = selection(args.marker, args.pytest_args)
    current["meta"] = {"stamp": stamp, "target": target.name, "url": target.url, "marker": args.marker,
                       "pytest_args": args.pytest_args, "selection": chosen,
                       "workers": args.workers, "pytest_exit": exit_status, "qa_commit": git_commit(ROOT),
                       "minutes": round((time.time() - started) / 60, 1), **target.describe()}
    results.write_text(json.dumps(current, indent=1, sort_keys=True), encoding="utf-8")

    baseline_path = find_baseline(target_dir, results, chosen)
    base = load(baseline_path) if baseline_path else None
    lists = compare(base, current)
    text = summary(current, base, baseline_path.name if baseline_path else None, lists)
    (target_dir / f"{stamp}.md").write_text(text, encoding="utf-8")
    print(text)
    say(f"saved {results.relative_to(ROOT)} and {stamp}.md; report: {(run_dir / 'report.html').relative_to(ROOT)}")
    if args.accept:
        shutil.copyfile(results, target_dir / baseline_name(chosen))
        say(f"this run is now the {target.name} baseline for {chosen or 'the whole suite'} ({baseline_name(chosen)})")
    if base is None:
        return 1 if lists["still failing"] else 0
    return 1 if lists["new failures"] else 0


def cmd_compare(args: argparse.Namespace) -> int:
    first, second = load(Path(args.first)), load(Path(args.second))
    lists = compare(first, second)
    name_a, name_b = (f"{Path(p).resolve().parent.name}/{Path(p).name}" for p in (args.first, args.second))
    print(f"# {name_a} -> {name_b}\n")
    print(f"- {name_a}: {counts(first)}\n- {name_b}: {counts(second)}\n")
    names = {"new failures": "Pass in the first, fail in the second", "fixed": "Fail in the first, pass in the second",
             "still failing": "Fail in both", "now skipped": "Pass in the first, skipped in the second",
             "missing": "Only in the first", "new tests": "Only in the second", "flaky": "Flaky in the second"}
    for key, title in names.items():
        print(f"## {title}: {len(lists[key])}")
        for test in lists[key]:
            print(f"- `{test}`")
        print()
    return 1 if lists["new failures"] or lists["fixed"] else 0


def cmd_snapshot_php(args: argparse.Namespace) -> int:
    path = Path(args.file)
    with open(path, "wb") as dump:
        result = subprocess.run(mariadb(args, "mariadb-dump --single-transaction --routines"), stdout=dump,
                                stderr=subprocess.PIPE)
    if result.returncode:
        path.unlink(missing_ok=True)
        say(f"snapshot failed: {result.stderr.decode(errors='replace').strip()}")
        return 2
    say(f"saved the PHP database to {path} ({path.stat().st_size // 1024} KiB)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)

    def php_options(sub: argparse.ArgumentParser) -> None:
        sub.add_argument("--php-db-container", default="ohrm-ref-db", help="the reference's database container")
        sub.add_argument("--php-db-name", default="orangehrm_mysql")
        sub.add_argument("--container-tool", choices=["podman", "docker"], help="default: podman, else docker")

    run = commands.add_parser("run", help="run the suite against a target and compare with its baseline")
    run.add_argument("target", choices=["port", "php", "url"])
    run.add_argument("-m", "--marker", help="pytest marker expression, e.g. smoke or 'employee or api'")
    run.add_argument("-n", "--workers", type=int, default=4, help="parallel workers (default 4; 1 = serial)")
    run.add_argument("--url", help="php/url targets: where OrangeHRM answers")
    run.add_argument("--app-dir", default=os.environ.get("ORANGEHRM_PYTHON_DIR", str(ROOT.parent / "OrangeHRM-Python")),
                     help="port target: the OrangeHRM-Python checkout (env ORANGEHRM_PYTHON_DIR)")
    run.add_argument("--port", type=int, default=8010, help="port target: where to serve (default 8010)")
    run.add_argument("--php-url", help="port target: also compare with the PHP OrangeHRM answering here, "
                                       "by running the A/B parity tests (tests/parity) against both")
    run.add_argument("--encrypt", action="store_true", help="port target: install with field encryption on")
    run.add_argument("--php-snapshot", help="php target: restore this database dump before the run")
    run.add_argument("--php-tz", help="php target: the server's timezone, used for the suite and browser "
                                      "(default: read from PHP in --php-app-container)")
    run.add_argument("--php-app-container", default="ohrm-ref-app", help="php target: the reference's app container")
    php_options(run)
    run.add_argument("--admin-user", default=os.environ.get("ORANGEHRM_USERNAME", "Admin"))
    run.add_argument("--admin-password", default=os.environ.get("ORANGEHRM_PASSWORD", "Ohrm@1423"))
    run.add_argument("--no-seed", action="store_true", help="skip scripts/seed_local_data.py")
    run.add_argument("--label", help="added to the run's name, e.g. before-ldap")
    run.add_argument("--accept", action="store_true", help="make this run the target's baseline")
    run.add_argument("--progress", type=int, default=60, help="seconds between progress lines (default 60)")
    run.epilog = "Anything after -- goes to pytest unchanged, e.g. -- -k leave --maxfail 5"
    run.set_defaults(func=cmd_run)

    comp = commands.add_parser("compare", help="compare two saved runs, e.g. the PHP run with the port run")
    comp.add_argument("first")
    comp.add_argument("second")
    comp.set_defaults(func=cmd_compare)

    snap = commands.add_parser("snapshot-php", help="save the PHP reference's database to a file")
    snap.add_argument("file")
    php_options(snap)
    snap.set_defaults(func=cmd_snapshot_php)

    argv = sys.argv[1:]
    extra = argv[argv.index("--") + 1:] if "--" in argv else []
    args = parser.parse_args(argv[:argv.index("--")] if "--" in argv else argv)
    args.pytest_args = extra
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
