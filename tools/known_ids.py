#!/usr/bin/env python3
"""Print the job ids already recorded in notes/applications-tracker.md.

The scheduled job check pastes these lists into its in-browser extraction
scripts, so offers already in the tracker (applied or skipped) are filtered out
before anything is read.

Output, one line each, space separated:
  INDEED     16-character Indeed job keys (jk)
  CT8        first 8 characters of Computrabajo offer ids (upper-case hex)
  GD6        last 6 digits of Glassdoor job ids (jl)
  BUMERAN    7-digit Bumeran/ZonaJobs ids

Usage: python3 tools/known_ids.py [--tracker notes/applications-tracker.md]
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def collect(text: str) -> dict:
    indeed = set(re.findall(r"(?<![0-9a-f])[0-9a-f]{16}(?![0-9a-f])", text))
    ct = set()
    for full in re.findall(r"(?<![0-9A-F])[0-9A-F]{32}(?![0-9A-F])", text):
        ct.add(full[:8])
    for short in re.findall(r"(?<![0-9A-Za-z])[0-9A-F]{8}(?![0-9A-Za-z])", text):
        if re.search(r"[A-F]", short) and re.search(r"[0-9]", short):
            ct.add(short)
    gd = set(m[-6:] for m in re.findall(r"(?<!\d)10\d{11}(?!\d)", text))
    gd.update(re.findall(r"\((\d{6})\b", text))
    gd.update(re.findall(r"\.\.\.(\d{6})\b", text))
    bumeran = set(re.findall(r"(?:Bumeran|ZonaJobs)[^|]{0,40}?(\d{7})\b", text))
    return {"INDEED": indeed, "CT8": ct, "GD6": gd, "BUMERAN": bumeran}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tracker", type=Path, default=ROOT / "notes" / "applications-tracker.md")
    args = parser.parse_args(argv)
    try:
        text = args.tracker.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"known_ids: cannot read {args.tracker}: {exc}", file=sys.stderr)
        return 2
    for name, ids in collect(text).items():
        print(f"{name} " + " ".join(sorted(ids)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
