#!/usr/bin/env python3
"""Test for check_tex_before_build.py. Builds nothing."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HOOK = Path(__file__).with_name("check_tex_before_build.py")
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp).resolve()
    offer = root / "offers" / "A"
    offer.mkdir(parents=True)
    (root / "notes").mkdir()
    (offer / "good.tex").write_text("{Jan 2020 - Present}\n")
    (offer / "bad.tex").write_text("{Jan 2020 -- Present}\n")
    (root / "notes" / "bad.tex").write_text("{Jan 2020 -- Present}\n")
    CASES = [  # blocked?, command
        (False, "ls -la"),
        (False, "which pdflatex"),
        (False, "pdflatex --version"),
        (False, "grep -n 'pdflatex -jobname' AGENTS.md"),
        (False, "cat > n.md <<'EOF'\npdflatex -jobname=CV x.tex\nEOF"),
        (False, "cd offers/A && pdflatex -interaction=nonstopmode -jobname=CV good.tex && rm -f *.aux"),
        (False, "pdflatex notes/bad.tex"),
        (False, "sed -i s/a/b/ offers/A/offer.md; pdflatex offers/A/good.tex"),
        (True, "pdflatex offers/A/bad.tex"),
        (True, f"cd {offer}\npdflatex -jobname=CV bad.tex > /dev/null"),
        (True, "(cd offers/A && pdflatex good.tex) && (cd offers/A; pdflatex bad.tex)"),
        (True, "cd offers/A; timeout 60 pdflatex bad.tex"),
        (True, "pdflatex offers/A/missing.tex"),
        (True, "for d in A; do pdflatex \"$d\"/good.tex; done"),
        (True, "cd offers/A && sed -i 's/ - / -- /' good.tex && pdflatex good.tex"),
        (True, "cd offers/A # don't stop\npdflatex bad.tex"),
        (True, "cd offers/A && pdflatex bad"),
    ]
    failed = 0
    for blocked, cmd in CASES:
        run = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({"cwd": str(root), "tool_input": {"command": cmd}}),
                             capture_output=True, text=True, env={**os.environ, "CLAUDE_PROJECT_DIR": str(root)})
        ok = run.returncode == (2 if blocked else 0) and not run.stdout and bool(run.stderr) == blocked
        failed += not ok
        print("ok  " if ok else "FAIL", run.returncode, repr(cmd), "" if ok else run.stderr)
print(f"{len(CASES) - failed}/{len(CASES)} passed")
sys.exit(bool(failed))
