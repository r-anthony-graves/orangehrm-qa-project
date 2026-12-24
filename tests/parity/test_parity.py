"""A/B parity: the same request to PHP OrangeHRM and to OrangeHRM-Python, answers compared.

Read requests and requests that must be refused only: the two apps are not changed by these tests.
"""

from __future__ import annotations

import pytest

from tests.parity.endpoints import EMPTY_CREATES, ROLE_PATHS, ROLES, UNKNOWN, read_paths, with_required
from tests.parity.known_differences import KNOWN
from utils import parity

pytestmark = [pytest.mark.parity, pytest.mark.api]


def check(path: str, php: parity.Answer, port: parity.Answer) -> None:
    result = parity.compare(path, php, port)
    known = KNOWN.get(parity.known_key(path))
    if known and result.identical:
        pytest.fail(f"{path} is listed as a known difference ({known}) but the two apps now answer alike: remove it from KNOWN")
    if known:
        pytest.xfail(f"known difference: {known}")
    assert result.identical, f"{path} differs between PHP and the port:\n  " + "\n  ".join(result.differences)


@pytest.mark.parametrize("path", read_paths())
def test_read_parity(both, path: str) -> None:
    php, port = both("seed.admin")
    check(path, parity.ask(php, with_required(path)), parity.ask(port, with_required(path)))


@pytest.mark.parametrize("path", ROLE_PATHS)
@pytest.mark.parametrize("user", ROLES)
def test_role_access_parity(both, user: str, path: str) -> None:
    php, port = both(user)
    check(path, parity.ask(php, path), parity.ask(port, path))


@pytest.mark.parametrize("path", ROLE_PATHS)
def test_signed_out_parity(both, path: str) -> None:
    php, port = both("")
    check(path, parity.ask(php, path), parity.ask(port, path))


@pytest.mark.parametrize("path", UNKNOWN)
def test_unknown_record_parity(both, path: str) -> None:
    php, port = both("seed.admin")
    check(path, parity.ask(php, path), parity.ask(port, path))


@pytest.mark.parametrize("path", EMPTY_CREATES)
def test_empty_create_parity(both, path: str) -> None:
    php, port = both("seed.admin")
    answers = [parity.send(session, "POST", path, {}) for session in (php, port)]
    assert all(a.status in (400, 422) for a in answers), f"{path}: an empty create must be refused, got {[a.status for a in answers]}"
    check(path, *answers)
