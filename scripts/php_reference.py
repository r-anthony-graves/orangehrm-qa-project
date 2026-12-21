"""The PHP reference: original OrangeHRM 5.9.1, the "before" system that OrangeHRM-Python is compared with.

    python scripts/php_reference.py create --snapshot artifacts/history/php/ref.sql   # build it, load the snapshot
    python scripts/php_reference.py create --seed                                     # or a fresh install plus test data
    python scripts/php_reference.py status                                            # is it up, installed, in the right time zone?
    python scripts/php_reference.py restore artifacts/history/php/ref.sql             # back to a known state
    python scripts/php_reference.py snapshot artifacts/history/php/ref.sql            # save the current state
    python scripts/php_reference.py start | stop
    python scripts/php_reference.py autostart                                         # start it again after a reboot
    python scripts/php_reference.py destroy --yes                                     # remove the pod and its data

`create` builds a podman pod from the official images, with everything that matters written down here rather than
in somebody's shell history:

- named volumes (<name>-db, <name>-app), so the data survives a container rebuild and `podman volume prune`;
- the host's time zone in PHP, MariaDB and the containers, so the suite needs no TZ=UTC: a reference in UTC is a
  day ahead of the browser every evening, and its timesheet tests fail;
- the port bound to 127.0.0.1 only;
- OrangeHRM installed with its own non-interactive installer (installer/cli_install.php), not by clicking through.

The database password is for a throwaway local reference: it never leaves 127.0.0.1. Standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP_IMAGE = "docker.io/orangehrm/orangehrm:5.9.1"
DB_IMAGE = "docker.io/library/mariadb:10.11"
DB_NAME = "orangehrm_mysql"


class Failed(Exception):
    """A step that went wrong, with a message that says what to do."""


def say(message: str) -> None:
    print(f"[php-reference {time.strftime('%H:%M:%S')}] {message}", flush=True)


def host_timezone() -> str:
    """The IANA name of this machine's time zone (America/Los_Angeles), or UTC if it can't be found."""
    if os.environ.get("TZ", "").strip(":"):
        return os.environ["TZ"].strip(":")
    try:
        target = os.readlink("/etc/localtime")
        return target.split("zoneinfo/", 1)[1]
    except (OSError, IndexError):
        return "UTC"


class Reference:
    def __init__(self, args: argparse.Namespace):
        self.args = args
        self.tool = args.container_tool or next((t for t in ("podman", "docker") if shutil.which(t)), None)
        if not self.tool:
            raise Failed("neither podman nor docker is available")
        self.pod = args.name
        self.app, self.db = f"{args.name}-app", f"{args.name}-db"
        self.url = f"http://127.0.0.1:{args.port}"

    # --- helpers --------------------------------------------------------------------------------------------
    def run(self, *command: str, check: bool = True, quiet: bool = False, **kwargs) -> subprocess.CompletedProcess:
        result = subprocess.run([self.tool, *command], capture_output=True, text=True, **kwargs)
        if check and result.returncode:
            raise Failed(f"{self.tool} {' '.join(command[:3])} failed: {(result.stderr or result.stdout).strip()}")
        return result

    def exists(self, kind: str, name: str) -> bool:
        return self.run(kind, "exists", name, check=False).returncode == 0

    def sql(self, statement: str) -> str:
        result = self.run("exec", self.db, "sh", "-c", f'mariadb -uroot -p"$MARIADB_ROOT_PASSWORD" -N -e "{statement}"',
                          check=False)
        if result.returncode:
            raise Failed(f"query failed: {result.stderr.strip()}")
        return result.stdout.strip()

    def http_status(self, path: str = "/web/index.php/auth/login") -> int | None:
        try:
            with urllib.request.urlopen(self.url + path, timeout=10) as response:
                return response.status
        except urllib.error.HTTPError as error:
            return error.code
        except OSError:
            return None

    def wait(self, what: str, ready, timeout: float = 180) -> None:
        deadline = time.monotonic() + timeout
        while not ready():
            if time.monotonic() > deadline:
                raise Failed(f"{what} not ready after {timeout:.0f} s; see `{self.tool} logs {self.app}` and {self.db}")
            time.sleep(2)

    def db_ready(self) -> bool:
        return self.run("exec", self.db, "healthcheck.sh", "--connect", "--innodb_initialized",
                        check=False).returncode == 0

    def installed(self) -> bool:
        check = self.run("exec", self.app, "test", "-s", "/var/www/html/lib/confs/Conf.php", check=False)
        return check.returncode == 0

    # --- commands -------------------------------------------------------------------------------------------
    def create(self) -> None:
        if self.exists("pod", self.pod):
            raise Failed(f"pod {self.pod} already exists: use `status`, or `destroy --yes` first to rebuild it")
        if bool(self.args.snapshot) == bool(self.args.seed):
            raise Failed("choose one: --snapshot FILE (a saved reference) or --seed (a fresh install plus test data)")
        if self.args.snapshot and not Path(self.args.snapshot).is_file():
            raise Failed(f"no snapshot at {self.args.snapshot}")
        tz = self.args.timezone or host_timezone()
        say(f"creating pod {self.pod} on {self.url}, time zone {tz}")
        for volume in (f"{self.pod}-db", f"{self.pod}-app"):
            if not self.exists("volume", volume):
                self.run("volume", "create", "--label", f"orangehrm-reference={self.pod}", volume)
        self.run("pod", "create", "--name", self.pod, "--label", "orangehrm-reference=1",
                 "-p", f"127.0.0.1:{self.args.port}:80")
        self.run("run", "-d", "--pod", self.pod, "--name", self.db, "-e", f"TZ={tz}",
                 "-e", f"MARIADB_ROOT_PASSWORD={self.args.db_password}",
                 "-v", f"{self.pod}-db:/var/lib/mysql", DB_IMAGE)  # MariaDB follows TZ (SYSTEM)
        # PHP takes its zone from php.ini, not TZ, so write one before Apache starts.
        start_app = ('printf "date.timezone=%s\\n" "$TZ" > /usr/local/etc/php/conf.d/zz-timezone.ini'
                     ' && exec docker-php-entrypoint apache2-foreground')
        self.run("run", "-d", "--pod", self.pod, "--name", self.app, "-e", f"TZ={tz}",
                 "-v", f"{self.pod}-app:/var/www/html", "--entrypoint", "sh", APP_IMAGE, "-c", start_app)
        self.wait("MariaDB", self.db_ready)
        self.wait("Apache", lambda: self.http_status("/") is not None)
        if self.installed():
            say("OrangeHRM is already installed in the app volume; keeping it")
        else:
            self.install()
        if self.args.snapshot:
            self.restore(self.args.snapshot)
        else:
            self.seed()
        self.status()

    def install(self) -> None:
        say("installing OrangeHRM with its command-line installer")
        config = {
            "database": {"hostName": "127.0.0.1", "hostPort": "3306", "databaseName": DB_NAME,
                         "privilegedDatabaseUser": "root", "privilegedDatabasePassword": self.args.db_password,
                         "useSameDbUserForOrangeHRM": "y", "orangehrmDatabaseUser": "root",
                         "orangehrmDatabasePassword": self.args.db_password, "isExistingDatabase": "n",
                         "enableDataEncryption": "n"},
            "admin": {"adminEmployeeFirstName": "Reference", "adminEmployeeLastName": "Admin",
                      "adminUserName": self.args.admin_user, "adminPassword": self.args.admin_password,
                      "workEmail": "admin@example.com", "contactNumber": "", "registrationConsent": False},
            "organization": {"name": "OrangeHRM Reference", "country": "US"},
            "license": {"agree": "y"},
        }
        # YAML is a superset of JSON, so the installer's YAML parser reads this as it is.
        with tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False) as handle:
            json.dump(config, handle)
        target = "/var/www/html/installer/cli_install_config.yaml"
        try:
            self.run("cp", handle.name, f"{self.app}:{target}")
            result = self.run("exec", "-w", "/var/www/html", self.app, "php", "installer/cli_install.php", check=False)
        finally:
            os.unlink(handle.name)
            self.run("exec", self.app, "rm", "-f", target, check=False)  # it holds the passwords
        if result.returncode or not self.installed():
            raise Failed(f"the installer failed:\n{result.stdout[-2000:]}{result.stderr[-2000:]}")
        self.run("exec", self.app, "chown", "-R", "www-data:www-data", "/var/www/html/lib/confs", "/var/www/html/src")
        self.wait("the sign-in page", lambda: self.http_status() == 200, timeout=60)

    def seed(self) -> None:
        say("adding the test data (scripts/seed_local_data.py)")
        env = {**os.environ, "BASE_URL": self.url, "ORANGEHRM_USERNAME": self.args.admin_user,
               "ORANGEHRM_PASSWORD": self.args.admin_password}
        result = subprocess.run([sys.executable, "scripts/seed_local_data.py"], cwd=ROOT, env=env,
                                capture_output=True, text=True)
        if result.returncode:
            raise Failed(f"seeding failed:\n{result.stderr[-2000:]}")

    def restore(self, path: str) -> None:
        say(f"restoring the database from {path}")
        with open(path, "rb") as dump:
            result = subprocess.run([self.tool, "exec", "-i", self.db, "sh", "-c",
                                     f'mariadb -uroot -p"$MARIADB_ROOT_PASSWORD" {DB_NAME}'],
                                    stdin=dump, capture_output=True)
        if result.returncode:
            raise Failed(f"restore failed: {result.stderr.decode(errors='replace').strip()}")

    def snapshot(self, path: str) -> None:
        target = Path(path)
        partial = target.with_suffix(target.suffix + ".partial")
        with open(partial, "wb") as dump:
            result = subprocess.run([self.tool, "exec", self.db, "sh", "-c",
                                     f'mariadb-dump -uroot -p"$MARIADB_ROOT_PASSWORD" --single-transaction --routines {DB_NAME}'],
                                    stdout=dump, stderr=subprocess.PIPE)
        if result.returncode:
            partial.unlink(missing_ok=True)
            raise Failed(f"snapshot failed: {result.stderr.decode(errors='replace').strip()}")
        partial.replace(target)  # an interrupted dump never replaces a good one
        say(f"saved the database to {target} ({target.stat().st_size // 1024} KiB)")

    def status(self) -> int:
        problems: list[str] = []
        if not self.exists("pod", self.pod):
            say(f"pod {self.pod}: missing (create it with `create`)")
            return 1
        for name in (self.app, self.db):
            state = self.run("inspect", name, "--format", "{{.State.Status}}", check=False).stdout.strip() or "missing"
            say(f"{name}: {state}")
            if state != "running":
                problems.append(f"{name} is {state}")
        mounts = self.run("inspect", self.db, "--format", "{{range .Mounts}}{{.Name}} {{end}}", check=False).stdout.split()
        if mounts and not any(m == f"{self.pod}-db" for m in mounts):
            problems.append("the database is in an anonymous volume, which `podman volume prune` would delete; "
                            "snapshot it, then rebuild with `destroy --yes` and `create --snapshot`")
        code = self.http_status()
        say(f"sign-in page: {code}")
        if code != 200:
            problems.append(f"the sign-in page returned {code}")
        if code == 200:
            host = host_timezone()
            php = self.run("exec", self.app, "php", "-r", "echo date_default_timezone_get();", check=False).stdout.strip()
            db_now = self.sql("SELECT DATE_FORMAT(NOW(), '%Y-%m-%d %H:%i')")
            here = time.strftime("%Y-%m-%d %H:%M")
            say(f"time zone: host {host}, PHP {php}, database clock {db_now} (host clock {here})")
            if php != host:
                problems.append(f"PHP runs in {php} but this machine in {host}: run the suite with TZ={php}, "
                                "or rebuild the reference")
            if db_now[:13] != here[:13]:
                problems.append("the database clock is in another time zone than this machine")
            employees = self.sql(f"SELECT COUNT(*) FROM {DB_NAME}.hs_hr_employee WHERE purged_at IS NULL")
            say(f"employees: {employees}")
        for problem in problems:
            say(f"PROBLEM: {problem}")
        if not problems:
            say("OK")
        return 1 if problems else 0

    def start(self) -> None:
        self.run("pod", "start", self.pod)
        self.wait("the sign-in page", lambda: self.http_status() == 200)
        say(f"started {self.pod} on {self.url}")

    def stop(self) -> None:
        self.run("pod", "stop", self.pod)
        say(f"stopped {self.pod}")

    def destroy(self) -> None:
        if not self.args.yes:
            raise Failed("this deletes the reference and its data; snapshot it first, then add --yes")
        self.run("pod", "rm", "-f", self.pod, check=False)
        for volume in (f"{self.pod}-db", f"{self.pod}-app"):
            self.run("volume", "rm", volume, check=False)
        say(f"removed pod {self.pod} and its volumes")

    def autostart(self) -> None:
        """A systemd user unit that starts the pod at login (and at boot, with lingering on)."""
        if self.tool != "podman" or not shutil.which("systemctl"):
            raise Failed("autostart needs podman and systemd")
        units = Path.home() / ".config" / "systemd" / "user"
        units.mkdir(parents=True, exist_ok=True)
        unit = units / f"{self.pod}.service"
        podman = shutil.which("podman")
        unit.write_text(f"""[Unit]
Description=OrangeHRM PHP reference ({self.pod}) for the QA suite
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart={podman} pod start {self.pod}
ExecStop={podman} pod stop {self.pod}

[Install]
WantedBy=default.target
""")
        subprocess.run(["systemctl", "--user", "daemon-reload"], check=True)
        subprocess.run(["systemctl", "--user", "enable", unit.name], check=True, capture_output=True)
        say(f"wrote and enabled {unit}; for a start at boot without logging in: loginctl enable-linger")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--name", default="ohrm-ref", help="pod name; containers are <name>-app and <name>-db")
    parser.add_argument("--port", type=int, default=8181, help="port on 127.0.0.1 (default 8181)")
    parser.add_argument("--container-tool", choices=["podman", "docker"], help="default: podman, else docker")
    parser.add_argument("--db-password", default=os.environ.get("ORANGEHRM_REF_DB_PASSWORD", "root"),
                        help="MariaDB root password (env ORANGEHRM_REF_DB_PASSWORD; local only)")
    parser.add_argument("--admin-user", default=os.environ.get("ORANGEHRM_USERNAME", "Admin"))
    parser.add_argument("--admin-password", default=os.environ.get("ORANGEHRM_PASSWORD", "Ohrm@1423"))
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("create", help="build the pod, install OrangeHRM, then load a snapshot or seed")
    create.add_argument("--snapshot", help="database dump to load after installing")
    create.add_argument("--seed", action="store_true", help="add the test data instead of loading a snapshot")
    create.add_argument("--timezone", help="IANA time zone (default: this machine's)")
    commands.add_parser("status", help="check the pod, the sign-in page, the time zone and the volumes")
    for name, text in (("restore", "load a database dump"), ("snapshot", "save the database to a dump")):
        commands.add_parser(name, help=text).add_argument("file")
    commands.add_parser("start")
    commands.add_parser("stop")
    commands.add_parser("autostart", help="start the pod with your systemd user session")
    commands.add_parser("destroy", help="remove the pod and its volumes").add_argument("--yes", action="store_true")
    args = parser.parse_args()
    try:
        reference = Reference(args)
        action = {"create": reference.create, "status": reference.status, "start": reference.start,
                  "stop": reference.stop, "destroy": reference.destroy, "autostart": reference.autostart,
                  "restore": lambda: reference.restore(args.file), "snapshot": lambda: reference.snapshot(args.file)}
        return action[args.command]() or 0
    except Failed as error:
        say(f"failed: {error}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
