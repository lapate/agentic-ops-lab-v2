"""Conflict check for parallel agents: list files changed by more than one branch.

Run it while several agent branches are open:

    .venv\\Scripts\\python.exe scripts\\check_overlap.py           (Windows)
    .venv/bin/python scripts/check_overlap.py                      (macOS/Linux)

It fetches from GitHub, compares every remote branch with origin/main, and prints
each file that two or more branches change. Exit code 1 means overlap was found.
"""

from __future__ import annotations

import subprocess
import sys
from collections import defaultdict


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def main() -> int:
    if "--no-fetch" not in sys.argv:
        git("fetch", "--prune", "origin")
    branches = [b for b in git("for-each-ref", "refs/remotes/origin", "--format=%(refname:short)").split()
                if b not in ("origin/main", "origin/HEAD", "origin")]
    touched = defaultdict(list)
    for branch in branches:
        for path in git("diff", "--name-only", f"origin/main...{branch}").split():
            touched[path].append(branch)
    print("Open branches compared with origin/main: " + (", ".join(branches) or "none"))
    overlap = {path: owners for path, owners in sorted(touched.items()) if len(owners) > 1}
    if not overlap:
        print("PASS: no file is changed by more than one branch.")
        return 0
    print("OVERLAP: these files are changed by more than one branch:")
    for path, owners in overlap.items():
        print(f"  - {path}: {', '.join(owners)}")
    print("Merge one branch first, then update the others from main and re-run the tests.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
