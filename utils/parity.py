"""A/B parity: send one request to PHP OrangeHRM and to OrangeHRM-Python, then compare what came back.

Only read requests are sent, so the two apps stay as they are. Two apps never hold the same ids, dates or
names, so the comparison looks at what a client depends on:

* the status code and the content type,
* the *shape* of a JSON body: the same keys, the same kinds of value (``null`` fits any kind), and
* for an error, the whole body, because clients read ``error.message`` and ``error.status``.

Values are compared as well, but only reported (``value_differences``): two installations legitimately differ.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Any

from playwright.sync_api import APIRequestContext

API_PREFIX = "/web/index.php/api/v2/"


@dataclass
class Answer:
    status: int
    content_type: str
    body: Any  # decoded JSON, or the text when the body is not JSON


@dataclass
class Comparison:
    path: str
    differences: list[str] = field(default_factory=list)
    value_differences: int = 0

    @property
    def identical(self) -> bool:
        return not self.differences


def ask(session: APIRequestContext, path: str) -> Answer:
    return send(session, "GET", path)


def send(session: APIRequestContext, method: str, path: str, body: Any = None) -> Answer:
    """One request. Only ``GET``, and ``POST`` with a body that must be refused, are used by the tests."""
    response = session.fetch(API_PREFIX + path, method=method, data=body, max_redirects=5)
    content_type = response.headers.get("content-type", "").split(";")[0].strip().lower()
    try:
        body: Any = response.json()
    except Exception:  # not JSON
        body = response.text()
    return Answer(response.status, content_type, body)


def kind(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    return "array" if isinstance(value, list) else "object"


def shape_differences(first: Any, second: Any, where: str = "$") -> list[str]:
    """Where the two bodies differ in structure. ``null`` matches anything, since seeded data may leave a field empty."""
    a, b = kind(first), kind(second)
    if a == "null" or b == "null":
        return []
    if a != b:
        return [f"{where}: {a} on PHP, {b} on the port"]
    if a == "object":
        found = [f"{where}.{key}: only on {'PHP' if key in first else 'the port'}"
                 for key in sorted(set(first) ^ set(second))]
        for key in sorted(set(first) & set(second)):
            found += shape_differences(first[key], second[key], f"{where}.{key}")
        return found
    if a == "array" and first and second:
        # every item of a list has one shape; comparing the first of each is enough and keeps the report short
        return shape_differences(first[0], second[0], f"{where}[0]")
    return []


def count_value_differences(first: Any, second: Any) -> int:
    if kind(first) != kind(second):
        return 1
    if isinstance(first, dict):
        return sum(count_value_differences(first[k], second[k]) for k in first.keys() & second.keys())
    if isinstance(first, list):
        return sum(count_value_differences(x, y) for x, y in zip(first, second)) + abs(len(first) - len(second))
    return int(first != second)


def compare(path: str, php: Answer, port: Answer) -> Comparison:
    result = Comparison(path)
    if php.status != port.status:
        result.differences.append(f"status: {php.status} on PHP, {port.status} on the port")
    if php.content_type != port.content_type:
        result.differences.append(f"content type: {php.content_type!r} on PHP, {port.content_type!r} on the port")
    if php.status == port.status and php.content_type == port.content_type == "application/json":
        if php.status >= 400:
            if php.body != port.body:
                result.differences.append(f"error body: {json.dumps(php.body)[:160]} on PHP, "
                                          f"{json.dumps(port.body)[:160]} on the port")
        else:
            result.differences += shape_differences(php.body, port.body)
            result.value_differences = count_value_differences(php.body, port.body)
    return result


def known_key(path: str) -> str:
    """The register's key for a request: the path without its query."""
    return re.sub(r"\?.*", "", path)
