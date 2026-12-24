"""The register of known differences between PHP OrangeHRM and OrangeHRM-Python.

A request listed here is expected to differ, so it shows as an expected failure (xfail) with its reason.
When it stops differing the test fails, so a fix in the port is noticed and the entry is removed.
Every entry must be explained in the port's README ("Differences from upstream") or in a bug report.
Keys are the request's path without its query, as in ``tests/parity/endpoints.py``.
"""

KNOWN: dict[str, str] = {}
