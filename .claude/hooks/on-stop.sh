#!/bin/bash
# Stop hook: Claude cannot end its turn while tools/check_repo.py fails.
# Exit 0: may stop. Exit 2: sent back, with the failures on stderr. After three tries it lets
# Claude stop and shows the user a warning, so a check that can never pass does not trap the session.
cd "$CLAUDE_PROJECT_DIR" || exit 2
tries="${TMPDIR:-/tmp}/job-search-check-$UID.tries"

if out=$(timeout 60 python3 tools/check_repo.py 2>&1 < /dev/null); then
  rm -f "$tries"
  exit 0
fi

echo try >> "$tries"
if [ "$(wc -l < "$tries")" -gt 3 ]; then
  rm -f "$tries"
  echo '{"systemMessage": "tools/check_repo.py still fails after three tries: run it to see what is wrong"}'
  exit 0
fi

{
  echo "tools/check_repo.py failed:"
  tail -c 6000 <<< "$out"
  echo "Fix the cause. If a check is wrong, tell the user instead of working around it."
} >&2
exit 2
