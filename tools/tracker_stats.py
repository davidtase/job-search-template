#!/usr/bin/env python3
"""Summarise the offers table of notes/applications-tracker.md as JSON.

Used by the `report` skill to build a pipeline dashboard. Each table row is
classified by its Status cell:
  needs_user   "Needs user" or "CV ready"
  applied      "Applied"
  skipped      "Skipped" (rows titled "Other ... results" are batches of several ads)
  other        anything else

Usage: python3 tools/tracker_stats.py [--tracker notes/applications-tracker.md]
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER = "| # | Site(s) | Role | Final company (agency) | Posted | Link | Folder | Status | Notes |"


def parse_rows(text: str):
    start = text.find(HEADER)
    if start < 0:
        raise ValueError("offers table header not found")
    rows = []
    for line in text[start:].splitlines()[2:]:
        if not line.startswith("|"):
            break
        cells = [c.strip().replace("\x00", "|") for c in line.replace("\\|", "\x00").strip().strip("|").split("|")]
        if len(cells) < 9:
            continue
        num, sites, role, company, posted, link, folder, status = cells[:8]
        notes = "|".join(cells[8:])
        rows.append({"n": num, "sites": sites, "role": role, "company": company,
                     "posted": posted, "folder": folder, "status": status, "notes": notes})
    return rows


def classify(row):
    s = row["status"].lower()
    if "needs user" in s or "cv ready" in s:
        return "needs_user"
    if "applied" in s:
        return "applied"
    if "skipped" in s:
        return "skipped"
    return "other"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tracker", type=Path, default=ROOT / "notes" / "applications-tracker.md")
    args = parser.parse_args(argv)
    rows = parse_rows(args.tracker.read_text(encoding="utf-8"))
    out = {"rows": [], "by_class": Counter(), "applied_by_site": Counter(),
           "applied_by_track": Counter(), "applied_by_day": Counter(), "batch_rows": 0}
    for r in rows:
        c = classify(r)
        batch = r["role"].lower().startswith("other ")
        out["batch_rows"] += batch
        out["by_class"][c] += 1
        if c == "applied":
            out["applied_by_site"][r["sites"].split(",")[0].split("→")[0].strip()] += 1
            out["applied_by_track"][r["folder"].strip("`").removeprefix("offers/").split("/")[0] or "-"] += 1
            m = re.search(r"Applied (?:again )?(\d{1,2} \w{3}|\d{4}-\d\d-\d\d)", r["status"])
            if m:
                out["applied_by_day"][m.group(1)] += 1
        out["rows"].append({**{k: r[k] for k in ("n", "sites", "role", "company", "folder")},
                            "class": c, "batch": batch, "status": r["status"][:160]})
    for k in ("by_class", "applied_by_site", "applied_by_track", "applied_by_day"):
        out[k] = dict(out[k])
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
