"""The local web server behind the page.

It can start programs on this computer, so it accepts only this computer: it listens on 127.0.0.1, checks the Host
header (which stops another website from reaching it through DNS rebinding), and requires a secret that is created at
each start and given only to its own page. The page sends test names, never a command.
"""

from __future__ import annotations

import json
import logging
import os
import secrets
from dataclasses import asdict
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from runner.catalog import ROOT
from runner.run import Runner, RunRefused, target_url
from utils.api_client import is_local

logger = logging.getLogger(__name__)

PAGE = Path(__file__).with_name("page.html")
REPORT = ROOT / "artifacts" / "reports" / "orangehrm_report.html"
MAX_BODY = 100_000


class Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = False  # on Windows, reuse would let two runners share one port

    def __init__(self, port: int, runner: Runner) -> None:
        super().__init__(("127.0.0.1", port), Handler)
        self.runner, self.token = runner, secrets.token_urlsafe(32)
        self.hosts = {f"{name}:{self.server_port}" for name in ("127.0.0.1", "localhost")}


class Handler(BaseHTTPRequestHandler):
    server: Server
    timeout = 30

    def do_GET(self) -> None:
        url = urlparse(self.path)
        if not self._from_this_computer():
            return
        if url.path == "/":
            self._page()
        elif url.path == "/api/state":
            query = parse_qs(url.query)
            try:
                run_id, after = (max(0, int(query.get(key, ["0"])[0])) for key in ("run", "after"))
            except ValueError:
                return self._json({"error": "run and after must be numbers"}, HTTPStatus.BAD_REQUEST)
            self._json(self.server.runner.state(run_id, after))
        elif url.path == "/report":
            if REPORT.exists():
                self._send(REPORT.read_bytes(), "text/html; charset=utf-8")
            else:
                self._json({"error": "There is no report yet. Run some tests first."}, HTTPStatus.NOT_FOUND)
        else:
            self._json({"error": "Not found"}, HTTPStatus.NOT_FOUND)

    def do_POST(self) -> None:
        if not self._from_this_computer():
            return
        if not secrets.compare_digest(self.headers.get("X-Runner-Token", "").encode(), self.server.token.encode()):
            return self._json({"error": "This page is out of date. Reload it."}, HTTPStatus.FORBIDDEN)
        try:
            length = int(self.headers.get("Content-Length", 0))
            if not 0 <= length <= MAX_BODY:
                raise ValueError("request is too large")
            body = json.loads(self.rfile.read(length) or b"{}")
            if self.path == "/api/run":
                names, role = body["tests"], body["role"]
                if not isinstance(names, list) or not all(isinstance(n, str) for n in names) or not isinstance(role, str):
                    raise ValueError("tests must be a list of names, and role a name")
                self.server.runner.start(names, role)
            elif self.path == "/api/stop":
                self.server.runner.stop(force=body.get("force") is True)
            else:
                return self._json({"error": "Not found"}, HTTPStatus.NOT_FOUND)
        except RunRefused as refused:
            return self._json({"error": str(refused)}, HTTPStatus.CONFLICT)
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            return self._json({"error": f"Bad request: {error}"}, HTTPStatus.BAD_REQUEST)
        except OSError as error:
            logger.exception("could not start or stop pytest")
            return self._json({"error": f"pytest could not be started or stopped: {error}"}, HTTPStatus.INTERNAL_SERVER_ERROR)
        self._json({"ok": True})

    def _from_this_computer(self) -> bool:
        if self.headers.get("Host") in self.server.hosts:
            return True
        self._json({"error": "Open this page at its 127.0.0.1 address."}, HTTPStatus.FORBIDDEN)
        return False

    def _page(self) -> None:
        runner, url = self.server.runner, target_url()
        data = {"tests": [asdict(test) for test in runner.catalog.values()], "last": runner.last, "token": self.server.token,
                "workers": runner.workers, "target": url, "local": is_local(url),
                "php": os.environ.get("PARITY_PHP_URL", "")}
        nonce = secrets.token_urlsafe(16)
        html = PAGE.read_text(encoding="utf-8").replace("__NONCE__", nonce).replace(
            "__DATA__", json.dumps(data).replace("<", "\\u003c"))
        self._send(html.encode(), "text/html; charset=utf-8", {
            "Content-Security-Policy": f"default-src 'none'; script-src 'nonce-{nonce}'; style-src 'unsafe-inline'; "
                                       "connect-src 'self'; img-src data:; frame-ancestors 'none'; base-uri 'none'"})

    def _json(self, value: dict, status: HTTPStatus = HTTPStatus.OK) -> None:
        self._send(json.dumps(value).encode(), "application/json", status=status)

    def _send(self, content: bytes, kind: str, headers: dict[str, str] | None = None,
              status: HTTPStatus = HTTPStatus.OK) -> None:
        self.send_response(status)
        for name, value in {"Content-Type": kind, "Content-Length": str(len(content)), "Cache-Control": "no-store",
                            "X-Content-Type-Options": "nosniff", "Referrer-Policy": "no-referrer", **(headers or {})}.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format: str, *args: object) -> None:
        logger.debug(format, *args)
