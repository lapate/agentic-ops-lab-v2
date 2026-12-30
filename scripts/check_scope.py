"""Drift check: fail if this branch changes files that its plan does not list.

Every task plan in plans/*.md has a "## Files to change" list. This script compares
the files changed on the current branch (committed, staged, unstaged and new) with
the union of those lists. Anything else is drift: the agent touched files it did not
plan to touch. CI runs this on every pull request; you can run it any time:

    .venv\\Scripts\\python.exe scripts\\check_scope.py            (Windows)
    .venv/bin/python scripts/check_scope.py                       (macOS/Linux)
"""

from __future__ import annotations

import argparse
import fnmatch
import re
import subprocess
import sys


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def changed_files(base: str) -> list[str]:
    merge_base = git("merge-base", base, "HEAD").strip()
    files = set(git("diff", "--name-only", merge_base).split())
    files |= set(git("ls-files", "--others", "--exclude-standard").split())
    return sorted(files)


def planned_files(plan_path: str) -> list[str]:
    text = open(plan_path, encoding="utf-8").read()
    match = re.search(r"^##\s+Files to change\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    if not match:
        return []
    paths = []
    for line in match.group(1).splitlines():
        line = line.strip()
        if line.startswith(("-", "*")):
            path = line[1:].strip().strip("`").split()[0].strip("`") if line[1:].strip() else ""
            if path:
                paths.append(path.replace("\\", "/"))
    return paths


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--base", default="origin/main", help="branch to compare with (default origin/main)")
    args = parser.parse_args()

    changed = changed_files(args.base)
    plans = [f for f in changed if fnmatch.fnmatch(f, "plans/*.md")]
    if not plans:
        print("No plan in plans/ changed on this branch, so there is nothing to compare. PASS")
        return 0

    allowed = set(plans)
    for plan in plans:
        listed = planned_files(plan)
        if not listed:
            print(f"FAIL: {plan} has no '## Files to change' list.")
            return 1
        allowed |= set(listed)

    drift = [f for f in changed if not any(fnmatch.fnmatch(f, pattern) for pattern in allowed)]
    print("Plans:   " + ", ".join(plans))
    print("Changed: " + ", ".join(changed))
    if drift:
        print("FAIL: changed but not in any plan (drift):")
        for f in drift:
            print("  - " + f)
        print("Either revert these files or update the plan and get it re-approved.")
        return 1
    print("PASS: every changed file is listed in the plan.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
