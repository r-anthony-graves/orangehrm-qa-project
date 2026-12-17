"""Turns the Markdown used in the documents into safe HTML.

It knows only what those documents use. Anything else stops the build, instead of appearing as stray symbols.
"""

from __future__ import annotations

import re
from html import escape
from pathlib import Path

from process_page.documents import DocumentError
from process_page.trace import GITHUB

OUTSIDE = ("https://www.orangehrm.com/", "https://opensource-demo.orangehrmlive.com/",
           "https://github.com/r-anthony-graves/orangehrm-qa-project/")
TOKEN = re.compile(r"`([^`]+)`|\*\*(.+?)\*\*|\*([^\s*](?:[^*]*[^\s*])?)\*|\[([^\]]+)\]\(([^)\s]+)\)")


def inline(text: str, source: Path, root: Path) -> str:
    """One line of text: code, bold, emphasis and links. Everything else is escaped."""
    parts, end = [], 0
    for match in TOKEN.finditer(text):
        parts.append(escape(text[end:match.start()]))
        code, bold, emphasis, label, target = match.groups()
        if code is not None:
            parts.append(f"<code>{escape(code)}</code>")
        elif bold is not None:
            parts.append(f"<strong>{inline(bold, source, root)}</strong>")
        elif emphasis is not None:
            parts.append(f"<em>{inline(emphasis, source, root)}</em>")
        else:
            parts.append(f'<a href="{escape(_address(target, source, root))}">{inline(label, source, root)}</a>')
        end = match.end()
    return "".join(parts) + escape(text[end:])


def _address(target: str, source: Path, root: Path) -> str:
    if target.startswith(OUTSIDE):
        return target
    file, hash_, anchor = target.partition("#")
    path = (source.parent / file).resolve()
    if ":" in target or target.startswith("/") or not file or not path.is_relative_to(root.resolve()) or not path.exists():
        raise DocumentError(f"{source.name} has a link the page can't use: {target}")
    return GITHUB + path.relative_to(root.resolve()).as_posix() + hash_ + anchor


def to_html(text: str, source: Path, root: Path) -> str:
    """A whole document. Headings move down one level, because the page has its own title."""
    lines = text.splitlines()
    out: list[str] = []
    at = 0

    def take(pattern: str) -> list[str]:
        """The run of lines from here that match."""
        nonlocal at
        start = at
        while at < len(lines) and re.match(pattern, lines[at]):
            at += 1
        return lines[start:at]

    def show(words: str) -> str:
        return inline(words.strip(), source, root)

    while at < len(lines):
        line, start = lines[at], at
        if not line.strip() or re.fullmatch(r"-{3,}", line):
            at += 1
        elif line.startswith("```"):
            end = next((n for n in range(at + 1, len(lines)) if lines[n].startswith("```")), None)
            if end is None:
                raise DocumentError(f"{source.name}, line {start + 1}: this code block never ends")
            out.append("<pre><code>" + escape("\n".join(lines[at + 1:end])) + "</code></pre>")
            at = end + 1
        elif heading := re.match(r"(#{1,4}) (.+)", line):
            level = len(heading[1]) + 1
            out.append(f"<h{level}>{show(heading[2])}</h{level}>")
            at += 1
        elif re.match(r"[-*] ", line):
            out.append("<ul>" + "".join(f"<li>{show(item[2:])}</li>" for item in take(r"[-*] ")) + "</ul>")
        elif re.match(r"\d+\. ", line):
            out.append("<ol>" + "".join(f"<li>{show(item.partition('. ')[2])}</li>" for item in take(r"\d+\. ")) + "</ol>")
        elif line.startswith("|"):
            out.append(_table(take(r"\|"), show))
        elif re.match(r"\s|<|>|!\[|#", line):
            raise DocumentError(f"{source.name}, line {start + 1}: the page can't show this formatting: {line.strip()[:60]}")
        else:
            out.append("<p>" + show(" ".join(part.strip() for part in take(r"(?![-*] |\d+\. |\||```|#|\s|<|>|!\[).+"))) + "</p>")
    return "\n".join(out)


def _table(lines: list[str], show) -> str:
    head, _, *body = [[show(cell) for cell in line.strip().strip("|").split("|")] for line in lines]
    cells = "".join(f"<th>{cell}</th>" for cell in head)
    rows = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in body)
    return f'<div class="scroll"><table><thead><tr>{cells}</tr></thead><tbody>{rows}</tbody></table></div>'
