#!/usr/bin/env python3
"""Check CV and letter sources for what AGENTS.md never allows.

Usage: python3 tools/check_tex.py FILE [FILE ...]
Exit 0: clean. Exit 1: findings printed as file:line. Exit 2: a file could not be read.
"""
import re
import sys
from pathlib import Path

I = re.IGNORECASE
RULES = [
    ("em dash (rule 2)", re.compile(r"—|---")),
    ("date range not joined by a single hyphen (rule 7)",
     re.compile(r"[^\W\d]{3,}\.? \d{4}\s*(?:--+|–)\s*(?:[^\W\d]{3,}\.? \d{4}|Present[e]?|Current|Actual)", I)),
    ("placeholder not filled in", re.compile(r"\[\[[^\]\n]*\]\]")),
    # Your own rules: one line per claim or wording that must never appear. Examples:
    # ("no Tableau: never used it", re.compile(r"\btableau\b", I)),
    # ("never call myself an expert", re.compile(r"\bexpert[oa]?\b", I)),
]


def main(paths) -> int:
    if not paths:
        print(__doc__, file=sys.stderr)
        return 2
    found = 0
    for path in paths:
        try:
            lines = Path(path).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError) as exc:
            print(f"check_tex: cannot read {path}: {exc}", file=sys.stderr)
            return 2
        for n, line in enumerate(lines, 1):
            text = re.sub(r"(?<!\\)%.*", "", line) if path.endswith(".tex") else line
            for name, rx in RULES:
                m = rx.search(text)
                if m:
                    found += 1
                    print(f"{path}:{n}: {name}: {m.group(0)!r}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
