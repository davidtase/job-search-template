#!/usr/bin/env python3
"""PreToolUse hook (Bash): block a LaTeX build of a CV or letter that breaks the rules in tools/check_tex.py.

Applies to .tex files under offers/ and cv/. Exit 0: allowed, prints nothing. Exit 2: blocked, reason on stderr.
Builds it cannot check (file missing, name in a variable, .tex edited in the same command) are blocked too.
Test: python3 .claude/hooks/test_check_tex_before_build.py
"""
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
ENGINES = {"pdflatex", "latexmk", "lualatex", "xelatex"}
OPERATOR = re.compile(r"^[;&|()]+$")
BEFORE_COMMAND = {"do", "then", "else", "{", "!", "time", "xargs", "nohup", "exec"}
EDITS_TEX = re.compile(r"(?:\bsed\s+-\S*i|\b(?:cp|mv|tee)\b)[^;&|\n]*\.tex\b|>\s*\S+\.tex\b")


def tokens(cmd):
    cmd = re.sub(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n.*?\n[ \t]*\2[ \t]*(?=\n|$)", r"\3", cmd, flags=re.S)
    cmd = cmd.replace("\\\n", " ").replace("\n", " ; ")
    try:
        lex = shlex.shlex(cmd, posix=True, punctuation_chars=True)
        lex.commenters = ""
        lex.whitespace_split = True
        return cmd, list(lex)
    except ValueError:
        return cmd, re.findall(r"[;&|()]+|[^\s;&|()]+", cmd)


def builds(toks, cwd):
    """Yield the .tex path of each LaTeX build, or None when the command does not name one."""
    here, stack = cwd, []
    for i, tok in enumerate(toks):
        if OPERATOR.match(tok):
            for c in tok:
                if c == "(":
                    stack.append(here)
                elif c == ")" and stack:
                    here = stack.pop()
            continue
        prev = toks[i - 1] if i else ";"
        starts = bool(OPERATOR.match(prev)) or prev in BEFORE_COMMAND or re.match(r"^\w+=", prev)
        args = []
        for t in toks[i + 1:]:
            if OPERATOR.match(t):
                break
            args.append(t)
        if tok == "cd" and starts:
            target = next((a for a in args if not a.startswith("-")), "~")
            here = Path(os.path.join(here, os.path.expanduser(os.path.expandvars(target))))
        elif os.path.basename(tok) in ENGINES:
            files = [a for a in args if a.endswith(".tex")]
            if files:
                for f in files:
                    yield Path(os.path.join(here, os.path.expanduser(os.path.expandvars(f))))
            elif starts and not {"--version", "-version", "--help", "-help"} & set(args):
                yield None


def main() -> int:
    data = json.load(sys.stdin)
    cmd = (data.get("tool_input") or {}).get("command") or ""
    if not any(e in cmd for e in ENGINES):
        return 0
    try:
        return check(cmd, Path(data.get("cwd") or os.getcwd()))
    except Exception as exc:  # a crash would let the build through
        print(f"Blocked: the CV check failed ({exc!r}). Fix {__file__}.", file=sys.stderr)
        return 2


def check(cmd, cwd) -> int:
    root = Path(os.environ.get("CLAUDE_PROJECT_DIR") or REPO).resolve()
    clean, toks = tokens(cmd)
    files = []
    for path in builds(toks, cwd):
        if path is None or not path.is_file():
            print(f"Blocked: cannot find the .tex file to check ({path or 'not named'}). Write the file first, then "
                  "build it in a separate command that names the .tex file, with no variable or wildcard.", file=sys.stderr)
            return 2
        path = path.resolve()
        if any((root / d) in path.parents for d in ("offers", "cv")):
            files.append(str(path))
    if not files:
        return 0
    if EDITS_TEX.search(clean):
        print("Blocked: edit the .tex file and build it in two separate commands, so the check sees the final text.",
              file=sys.stderr)
        return 2
    run = subprocess.run([sys.executable, str(REPO / "tools" / "check_tex.py"), *files], capture_output=True, text=True)
    if run.returncode:
        print("Blocked: fix these lines in the .tex file, then build again.\n" + run.stdout + run.stderr, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
