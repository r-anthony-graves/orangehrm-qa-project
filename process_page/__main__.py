"""``python -m process_page``: build ``docs/index.html``. ``--check`` only says whether it is up to date."""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

from process_page.documents import PLAN, ROOT, DocumentError, load
from process_page.markup import to_html
from process_page.trace import link

logger = logging.getLogger("process_page")

TEMPLATE = Path(__file__).with_name("page.html")
APPROACH = "## Test Approach\n"


def render(root: Path) -> str:
    """The finished page. The same documents always give the same text."""
    docs = load(root)
    data = link(docs, root)
    for item, defect in zip(data["defects"], docs.defects, strict=True):
        item["expected"], item["actual"] = (to_html(text, defect.file, root) for text in (defect.expected, defect.actual))
    data["plan"] = to_html(docs.plan, root / PLAN, root)
    if APPROACH not in docs.plan:
        raise DocumentError(f"{Path(PLAN).name} has no Test Approach section")
    data["approach"] = to_html(docs.plan.partition(APPROACH)[2].partition("\n## ")[0], root / PLAN, root)
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return TEMPLATE.read_text(encoding="utf-8").replace("__DATA__", text)


def main(arguments: list[str] | None = None, root: Path = ROOT) -> int:
    parser = argparse.ArgumentParser(prog="python -m process_page", description="Build the testing process page from the documents.")
    parser.add_argument("--check", action="store_true", help="only say whether the page is up to date")
    options = parser.parse_args(arguments)
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    page = root / "docs" / "index.html"
    try:
        html = render(root)
    except (ValueError, SyntaxError) as error:
        logger.error("The page was not built:\n%s", error)
        return 1
    if options.check:
        # read_text turns Windows line endings into plain ones, so a Windows checkout isn't called out of date.
        if not page.exists() or page.read_text(encoding="utf-8") != html:
            logger.error("docs/index.html is out of date. Run: python -m process_page")
            return 1
        logger.info("docs/index.html is up to date")
        return 0
    draft = page.with_suffix(".tmp")
    draft.write_text(html, encoding="utf-8", newline="\n")
    draft.replace(page)
    logger.info("Wrote docs/index.html (%d KB)", len(html.encode("utf-8")) // 1024)
    return 0


if __name__ == "__main__":
    sys.exit(main())
