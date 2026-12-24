"""The parity comparison itself, tested without either app: it must notice real differences and ignore noise."""

from __future__ import annotations

import pytest

from utils.parity import Answer, compare

pytestmark = pytest.mark.parity

JSON = "application/json"


def answer(body, status: int = 200, content_type: str = JSON) -> Answer:
    return Answer(status, content_type, body)


def test_diff_engine_notices_real_differences() -> None:
    listing = {"data": [{"id": 1, "name": "a"}], "meta": {"total": 1}}
    cases = {
        "status": (answer(listing), answer(listing, 403)),
        "content type": (answer(listing), answer("<html>", content_type="text/html")),
        "a missing key": (answer(listing), answer({"data": [{"id": 1}], "meta": {"total": 1}})),
        "a changed kind of value": (answer(listing), answer({"data": [{"id": "1", "name": "a"}], "meta": {"total": 1}})),
        "an error message": (answer({"error": {"message": "Not Found"}}, 404), answer({"error": {"message": "Missing"}}, 404)),
    }
    for name, (php, port) in cases.items():
        assert not compare("x", php, port).identical, f"{name} was not noticed"


def test_diff_engine_ignores_noise() -> None:
    php = answer({"data": [{"id": 1, "name": "Local", "end": None}], "meta": {"total": 3}})
    port = answer({"data": [{"id": 9, "name": "OrangeHRM", "end": "2026-01-01"}, {"id": 10, "name": "x", "end": None}],
                   "meta": {"total": 7}})
    result = compare("x", php, port)
    assert result.identical, result.differences
    assert result.value_differences > 0, "values differ, which is reported but is not a failure"
