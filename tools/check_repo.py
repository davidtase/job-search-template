#!/usr/bin/env python3
"""Checks this repo has to pass before work is called done.

Run by the Stop hook (.claude/hooks/on-stop.sh) and by hand. CVs, letters, PDFs and tracker rows
are checked only when they changed since --base, so what was already sent stays as it was sent.

Usage: python3 tools/check_repo.py [--base COMMIT]     (default: origin/main)
Exit 0: all passed. Exit 1: the failures are listed.
"""
import argparse
import ast
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from tracker_stats import parse_rows  # noqa: E402

TRACKER = "notes/applications-tracker.md"
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"


def run(*cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def git(*args):
    r = subprocess.run(("git", "-c", "core.quotePath=false", *args), cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def changed_files(base):
    names = git("diff", "--name-only", "--diff-filter=d", base).splitlines()
    names += git("ls-files", "--others", "--exclude-standard").splitlines()
    return sorted(set(names))


def check_scripts(base):
    for f in [*ROOT.glob("tools/*.py"), *ROOT.glob(".claude/hooks/*.py")]:
        try:
            ast.parse(f.read_text(encoding="utf-8"))
        except SyntaxError as exc:
            yield f"{f.relative_to(ROOT)}: {exc}"
    try:
        json.loads((ROOT / ".claude/settings.json").read_text(encoding="utf-8"))
    except ValueError as exc:
        yield f".claude/settings.json: {exc}"


def check_build_hook(base):
    code, out = run(sys.executable, ".claude/hooks/test_check_tex_before_build.py")
    if code:
        yield out.strip()


def check_texts(base):
    files = [f for f in changed_files(base) if f.startswith(("offers/", "cv/"))
             and (f.endswith(".tex") or f.endswith("cover_letter.md"))]
    if files:
        code, out = run(sys.executable, "tools/check_tex.py", *files)
        if code:
            yield out.strip()


def check_pdfs(base):
    for f in changed_files(base):
        if f.startswith(("offers/", "cv/")) and Path(f).name in ("CV.pdf", "Cover_Letter.pdf"):
            code, out = run(sys.executable, "tools/verify_pdf.py", f, "--pages", "1", "--ascii-dates")
            if code:
                yield out.strip()


def check_tracker(base):
    rows = parse_rows((ROOT / TRACKER).read_text(encoding="utf-8"))
    for n, count in Counter(r["n"] for r in rows).items():
        if count > 1:
            yield f"{TRACKER}: row number {n} is used {count} times"
    for line in git("diff", "--unified=0", base, "--", TRACKER).splitlines():
        m = re.match(r"\+\| (\d+) \|", line)
        if m and len(re.split(r"(?<!\\)\|", line)) != 11:
            yield f"{TRACKER}: row {m[1]} does not have 9 cells (write a | inside a cell as \\|)"


def check_private(base):
    tracked = [f for f in git("ls-files", "private").splitlines() if f != "private/.gitkeep"]
    if tracked:
        yield "private/ must not be in git: " + ", ".join(tracked)


CHECKS = {
    "scripts and settings parse": check_scripts,
    "CV build hook tests": check_build_hook,
    "changed CVs and letters follow the writing rules": check_texts,
    "changed PDFs have one page and ASCII dates": check_pdfs,
    "tracker rows": check_tracker,
    "personal documents stay out of git": check_private,
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--base", default="origin/main")
    base = parser.parse_args().base
    if run("git", "cat-file", "-e", f"{base}^{{commit}}")[0]:
        print(f"base {base} not found: checking every file")
        base = EMPTY_TREE
    failed = 0
    for name, check in CHECKS.items():
        try:
            problems = list(check(base))
        except Exception as exc:  # a check that crashes has not passed
            problems = [f"the check crashed: {exc!r}"]
        print(("FAIL  " if problems else "ok    ") + name)
        for p in problems:
            print("      " + p.replace("\n", "\n      "))
        failed += bool(problems)
    print(f"{failed} of {len(CHECKS)} checks failed" if failed else "all checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
