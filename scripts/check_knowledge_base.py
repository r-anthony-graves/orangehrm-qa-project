"""Check that docs/knowledge-base/ still matches the automated tests.

Fails (exit code 1) when a test has no entry, an entry describes a test that no longer exists, a
test is described twice, an entry lacks a required section, or a relative link or image is broken.

It cannot judge whether an explanation or a "Latest result" is still true; review those by hand.

Read-only and offline: it parses the test files without importing or running them, and it does
not request external (http/https) links.

Usage (from anywhere):
    python scripts/check_knowledge_base.py
"""

from __future__ import annotations

import ast
import logging
import re
import sys
from dataclasses import dataclass
from pathlib import Path

logger = logging.getLogger("check_knowledge_base")

ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = ROOT / "tests"
KB_DIR = ROOT / "docs" / "knowledge-base"

REQUIRED_SECTIONS = ("Checks", "Why it matters", "Pass means", "Fail means", "Latest result")

HEADING = re.compile(r"^#{1,6} +(.+?) *$", re.MULTILINE)
# An entry is a "### Title" heading followed by a line that starts with the test name in backticks.
ENTRY = re.compile(r"^### +(?P<title>.+?) *\n+`(?P<test>test_\w+)`(?P<body>.*?)(?=^#{1,3} |\Z)",
                   re.MULTILINE | re.DOTALL)
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
CODE_FENCE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)


@dataclass(frozen=True)
class Entry:
    """One test's description in the knowledge base."""

    test: str
    title: str
    page: Path
    body: str


def find_tests(tests_dir: Path) -> dict[str, Path]:
    """Map every ``test_*`` function under ``tests_dir`` to its file.

    Raises:
        ValueError: two tests share a name, so an entry could not say which one it describes.
        SyntaxError: a test file cannot be parsed.
    """
    found: dict[str, Path] = {}
    for path in sorted(tests_dir.rglob("test_*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith("test_"):
                if node.name in found:
                    raise ValueError(f"{node.name} is defined in both {found[node.name]} and {path}")
                found[node.name] = path
    return found


def find_entries(pages: dict[Path, str]) -> list[Entry]:
    return [Entry(m["test"], m["title"], page, m["body"]) for page, text in pages.items() for m in ENTRY.finditer(text)]


def heading_anchors(text: str) -> set[str]:
    """The anchors GitHub generates for a page's headings (repeated headings get -1, -2, ...)."""
    anchors: set[str] = set()
    seen: dict[str, int] = {}
    for heading in HEADING.findall(CODE_FENCE.sub("", text)):
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        anchors.add(f"{slug}-{count}" if count else slug)
    return anchors


def check_entries(tests: dict[str, Path], entries: list[Entry]) -> list[str]:
    problems: list[str] = []
    pages_by_test: dict[str, list[str]] = {}
    for entry in entries:
        pages_by_test.setdefault(entry.test, []).append(entry.page.name)
        for section in REQUIRED_SECTIONS:
            if f"**{section}:**" not in entry.body:
                problems.append(f"{entry.page.name}: '{entry.title}' has no '{section}' section")

    for name in sorted(tests.keys() - pages_by_test.keys()):
        problems.append(f"no entry for {name} ({tests[name].relative_to(ROOT).as_posix()})")
    for name in sorted(pages_by_test.keys() - tests.keys()):
        problems.append(f"{pages_by_test[name][0]}: describes {name}, which no longer exists")
    for name, names in sorted(pages_by_test.items()):
        if len(names) > 1:
            problems.append(f"{name} is described more than once: {', '.join(names)}")
    return problems


def check_links(pages: dict[Path, str]) -> list[str]:
    """Report relative links whose file, or heading within a Markdown file, does not exist."""
    problems: list[str] = []
    for page, text in pages.items():
        for target in LINK.findall(CODE_FENCE.sub("", text)):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            file_part, _, anchor = target.partition("#")
            destination = (page.parent / file_part).resolve() if file_part else page
            if not destination.exists():
                problems.append(f"{page.name}: broken link {target}")
            elif anchor and destination.suffix == ".md":
                if anchor not in heading_anchors(destination.read_text(encoding="utf-8")):
                    problems.append(f"{page.name}: no heading matches {target}")
    return problems


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    try:
        tests = find_tests(TESTS_DIR)
        pages = {path: path.read_text(encoding="utf-8") for path in sorted(KB_DIR.glob("*.md"))}
    except (OSError, SyntaxError, ValueError) as exc:
        logger.error("could not read the tests or the knowledge base: %s", exc)
        return 1
    # Without this, a wrong path would look like a clean result.
    if not tests or not pages:
        logger.error("found %d tests in %s and %d pages in %s", len(tests), TESTS_DIR, len(pages), KB_DIR)
        return 1

    entries = find_entries(pages)
    problems = check_entries(tests, entries) + check_links(pages)
    for problem in problems:
        logger.error(problem)
    if problems:
        logger.error("%d problem(s) found", len(problems))
        return 1
    logger.info("OK: %d tests, %d entries, %d pages", len(tests), len(entries), len(pages))
    return 0


if __name__ == "__main__":
    sys.exit(main())
