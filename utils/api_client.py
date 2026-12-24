"""Helpers for API-level tests.

Uses Playwright's ``APIRequestContext`` (already a dependency), so the API tests
need no extra packages. OrangeHRM's REST API (v2) is session-cookie based: log in
through the normal login form (CSRF token + credentials) and the same cookie jar
then authenticates every ``/api/v2`` call.

Security notes
  * Credentials are only ever sent to ``base_url``; they are never logged and
    never echoed in assertion messages.
  * ``is_local`` gates every write/role test so mutating calls never reach a
    shared/public OrangeHRM instance.
"""

from __future__ import annotations

import html
import logging
import re
from typing import Any
from urllib.parse import urlparse

from playwright.sync_api import APIRequestContext, APIResponse, Playwright

logger = logging.getLogger(__name__)

API = "/web/index.php/api/v2"
LOGIN_PAGE = "/web/index.php/auth/login"
LOGIN_SUBMIT = "/web/index.php/auth/validate"
# PHP OrangeHRM hands the token to its Vue form as `:token="..."`; OrangeHRM-Python's server-built form uses a hidden input.
LOGIN_TOKEN = re.compile(r':token="([^"]+)"|<input[^>]*name="_token"[^>]*value="([^"]+)"')
LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1", "[::1]"}


class ApiLoginError(RuntimeError):
    """Login did not produce an authenticated session (bad/disabled account, no CSRF token...)."""


def is_local(base_url: str) -> bool:
    """True when ``base_url`` points at this machine (safe to write to)."""
    return (urlparse(base_url).hostname or "") in LOCAL_HOSTS


def anonymous_session(playwright: Playwright, base_url: str) -> APIRequestContext:
    """A session with no cookies, for unauthenticated-access checks."""
    return playwright.request.new_context(base_url=base_url)


def open_session(playwright: Playwright, base_url: str, username: str, password: str) -> APIRequestContext:
    """Log in through the login form and return the authenticated API context.

    The caller owns the returned context and must ``dispose()`` it.

    Raises:
        ApiLoginError: the login form was unreachable, had no CSRF token, or the
            credentials were rejected.
    """
    ctx = playwright.request.new_context(base_url=base_url)
    try:
        page = ctx.get(LOGIN_PAGE)
        match = LOGIN_TOKEN.search(page.text())
        if not page.ok or not match:
            raise ApiLoginError(f"could not read the login form from {base_url} (HTTP {page.status})")
        token = html.unescape(match.group(1) or match.group(2)).strip('"')
        resp = ctx.post(LOGIN_SUBMIT, form={"_token": token, "username": username, "password": password})
        if "/auth/login" in resp.url or "dashboard" not in resp.url:
            raise ApiLoginError(f"login rejected for user '{username}'")
    except Exception:
        ctx.dispose()
        raise
    logger.info("API session opened for '%s'", username)
    return ctx


def body_snippet(resp: APIResponse, limit: int = 300) -> str:
    """Short response body for assertion messages (never includes request data)."""
    try:
        return resp.text()[:limit]
    except Exception:  # response already disposed
        return "<unreadable body>"


def expect_status(resp: APIResponse, status: int) -> APIResponse:
    """Assert the status code, showing the body in the failure message."""
    assert resp.status == status, (
        f"{resp.url} -> HTTP {resp.status}, expected {status}: {body_snippet(resp)}"
    )
    return resp


def get_json(ctx: APIRequestContext, path: str, *, status: int = 200, **params: Any) -> dict[str, Any]:
    """GET ``/api/v2/<path>`` and return the decoded JSON body."""
    resp = ctx.get(f"{API}/{path}", params=params or None)
    return expect_status(resp, status).json()


def invalid_param_keys(resp: APIResponse) -> set[str]:
    """The ``invalidParamKeys`` set of a 422 validation error response."""
    body = resp.json()
    return set(body.get("error", {}).get("data", {}).get("invalidParamKeys", []))
