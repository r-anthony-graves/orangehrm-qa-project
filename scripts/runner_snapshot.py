"""Write a read-only copy of the test runner page, with the results of one recorded run, for a public web page.

    python scripts/runner_snapshot.py artifacts/history/port/<run>/junit.xml out/index.html "December 24, 2026"

The copy can't start tests: it has no server behind it. Failure messages lose their file paths and addresses.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from runner.catalog import build, collect, last_results  # noqa: E402

PATHS = re.compile(r"[A-Za-z]:[\\/][^\s'\"]*|/(?:Users|home)/[^\s'\"]*")
ADDRESSES = re.compile(r"https?://(?:localhost|127\.0\.0\.1|\[::1\])[^\s'\"]*")


def clean(message: str) -> str:
    return ADDRESSES.sub("<the app>", PATHS.sub("<path>", message))[:400]


def main(junit: str, output: str, day: str) -> None:
    results = last_results(Path(junit))
    for result in results.values():
        result["m"] = clean(result["m"])
    from dataclasses import asdict
    catalog = build(collect())
    data = {"tests": [asdict(test) for test in catalog.values()], "last": results, "token": "", "workers": 4,
            "target": "snapshot", "local": True, "php": "", "snapshot": True}
    html = (ROOT / "runner" / "page.html").read_text(encoding="utf-8")
    html = html.replace("__NONCE__", "snapshot").replace("__DATA__", json.dumps(data).replace("<", "\\u003c"))
    note = (f"Snapshot of the last recorded run ({day}). Read-only: this copy can't start tests. "
            "To run them, start the runner on your own machine with python -m runner.")
    html = html.replace("draw(); poll();", f"$('target').textContent={json.dumps(note)}; draw();")
    html = html.replace("</style>", "#foot{display:none}\n</style>", 1)
    html = html.replace("<title>", "<title>Snapshot: ", 1)
    html = html.replace("https://r-anthony-graves.github.io/orangehrm-qa-project/", "/qa/").replace("target=\"_blank\" rel=\"noopener\">How this was tested", ">How this was tested (the testing process page)")
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    Path(output).write_text(html, encoding="utf-8")
    print(f"Wrote {output}: {len(catalog)} tests, {len(results)} results")


if __name__ == "__main__":
    main(*sys.argv[1:4])
