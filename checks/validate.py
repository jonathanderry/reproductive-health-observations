# SPDX-License-Identifier: MIT
"""Check the fictional corpus and local Markdown paths without network access."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

FIELDS = ("id", "input", "target", "answer", "reverse")
LINK = re.compile(r'\]\(\s*(?:<([^>]+)>|([^\s)]+))|^ {0,3}\[[^\]]+\]:\s*(\S+)')


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def fixture_errors(path):
    try:
        cases = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, RecursionError):
        yield "fixtures/cases.json missing or invalid JSON"
        return
    if not isinstance(cases, list) or not cases:
        yield "expected a nonempty case array"
        return
    seen = set()
    for index, case in enumerate(cases, 1):
        if not isinstance(case, dict):
            yield f"case {index} must be an object"
            continue
        for field in FIELDS:
            if not nonblank(case.get(field)):
                yield f"case {index} needs nonblank text in {field}"
        if nonblank(case.get("id")):
            identifier = case["id"].strip()
            if identifier in seen:
                yield f"case {index} has duplicate id"
            seen.add(identifier)
        outcome = case.get("outcome")
        loss = case.get("loss")
        if outcome not in ("exact", "partial", "unsupported"):
            yield f"case {index} has invalid outcome"
        if not isinstance(loss, list) or not all(map(nonblank, loss)):
            yield f"case {index} needs a loss array of nonblank strings"
        elif bool(loss) != (outcome != "exact"):
            yield f"case {index} loss conflicts with outcome"


def link_errors(root):
    for page in sorted(root.rglob("*.md")):
        relative = page.relative_to(root)
        if ".git" in relative.parts or page.is_symlink():
            continue
        for number, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            for match in LINK.finditer(line):
                target = match.group(match.lastindex).strip("<>")
                try:
                    url = urlsplit(target)
                    if url.scheme or url.netloc or not url.path:
                        continue
                    path = (page.parent / unquote(url.path)).resolve()
                    if path.is_relative_to(root) and path.exists():
                        continue
                except (ValueError, OSError, RuntimeError):
                    pass
                yield f"{relative}:{number} missing or unsafe local link"


def check(root):
    root = root.resolve()
    data = root / "fixtures/cases.json"
    errors = (["fixture symlink not allowed"] if data.parent.is_symlink() or data.is_symlink()
              else list(fixture_errors(data)))
    return errors + list(link_errors(root))


if __name__ == "__main__":
    errors = check(Path(__file__).resolve().parents[1])
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        sys.exit(1)
    print("Corpus checks passed. Implementation compliance remains unverified.")
