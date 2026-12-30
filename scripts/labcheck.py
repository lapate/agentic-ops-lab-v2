"""Lab checkpoint: verify the repository is in the state a lab phase expects.

Run from the repository root after you finish a phase:

    .venv\\Scripts\\python.exe scripts\\labcheck.py 4        (Windows)
    .venv/bin/python scripts/labcheck.py 4                    (macOS/Linux)

Every line prints PASS or FAIL with a hint. It only reads files and runs the
tests; it never changes anything. Phases with no file to check say so.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys

RESULTS: list[bool] = []


def check(ok: bool, label: str, hint: str = "") -> bool:
    RESULTS.append(bool(ok))
    print(("PASS  " if ok else "FAIL  ") + label + ("" if ok or not hint else f"\n      -> {hint}"))
    return bool(ok)


def read(path: str) -> str:
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except OSError:
        return ""


def frontmatter(path: str) -> dict:
    text = read(path)
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    data: dict = {}
    if not match:
        return data
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            data[key.strip()] = value.strip()
    if "tools" in data:
        raw = data["tools"]
        items = re.findall(r"['\"]([^'\"]+)['\"]", raw) or [t.strip() for t in raw.strip("[]").split(",") if t.strip()]
        data["tools"] = items
    data["_body"] = text[match.end():]
    return data


def run_tests(test_file: str) -> tuple[int, int, int, str]:
    proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-rs", test_file], capture_output=True, text=True)
    out = proc.stdout + proc.stderr
    def count(word: str) -> int:
        m = re.search(r"(\d+) " + word, out)
        return int(m.group(1)) if m else 0
    return count("passed"), count("failed") + count("error"), count("skipped"), out


def module_built(module: str, expected: int) -> None:
    passed, failed, skipped, _ = run_tests(f"tests/test_{module}.py")
    check(passed == expected and failed == 0 and skipped == 0,
          f"tests/test_{module}.py: {expected} passed, 0 failed, 0 skipped (got {passed} passed, {failed} failed, {skipped} skipped)",
          f"run the test file yourself to see why: python -m pytest -q tests/test_{module}.py")


def git(*args: str) -> str:
    proc = subprocess.run(["git", *args], capture_output=True, text=True)
    return proc.stdout.strip() if proc.returncode == 0 else ""


def scope_passes() -> None:
    proc = subprocess.run([sys.executable, "scripts/check_scope.py"], capture_output=True, text=True)
    check(proc.returncode == 0, "scripts/check_scope.py passes (no drift)", proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else proc.stderr.strip())


def plan_is_valid(path: str, allowed_files: set[str]) -> None:
    text = read(path)
    if not check(bool(text), f"{path} exists", "save the approved plan from the Planner into this file"):
        return
    for section in ("Goal", "Inputs", "Steps", "Files to change", "Success criteria", "Risks and open questions", "Progress", "Decisions"):
        check(re.search(rf"^##\s+{re.escape(section)}\s*$", text, re.M) is not None, f"plan has a '## {section}' section")
    steps = re.search(r"^##\s+Steps\s*$(.*?)(?=^##\s)", text, re.M | re.S)
    numbered = re.findall(r"^\s*\d+\.\s+\S", steps.group(1), re.M) if steps else []
    check(len(numbered) >= 2, f"plan has at least 2 numbered steps (found {len(numbered)})")
    sys.path.insert(0, "scripts")
    from check_scope import planned_files  # noqa: E402
    files = set(planned_files(path))
    check(bool(files) and files <= allowed_files, f"Files to change only lists {sorted(allowed_files)} (found {sorted(files)})",
          "the plan must not touch tests, specs or other modules; send it back to the Planner")
    crit = re.search(r"^##\s+Success criteria\s*$(.*?)(?=^##\s)", text, re.M | re.S)
    check(bool(crit) and "pytest" in crit.group(1), "Success criteria names the pytest command")
    risks = re.search(r"^##\s+Risks and open questions\s*$(.*?)(?=^##\s)", text, re.M | re.S)
    check(bool(risks) and "NOT READY" not in text, "plan is not marked NOT READY (open questions answered)")


def plan_done(path: str) -> None:
    text = read(path)
    prog = re.search(r"^##\s+Progress\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    body = prog.group(1) if prog else ""
    ticked, open_ = len(re.findall(r"- \[[xX]\]", body)), len(re.findall(r"- \[ \]", body))
    check(ticked >= 2 and open_ == 0, f"{path}: every Progress step is ticked ({ticked} ticked, {open_} open)",
          "the agent must tick each step in the plan as it finishes it")


def agent(path: str, must: set[str], must_not: set[str]) -> dict:
    fm = frontmatter(path)
    if not check(bool(fm), f"{path} exists with YAML frontmatter between --- lines"):
        return fm
    check(bool(fm.get("description")), f"{path}: has a description")
    tools = set(fm.get("tools") or [])
    check(must <= tools, f"{path}: tools include {sorted(must)} (found {sorted(tools)})")
    check(not (tools & must_not) and "*" not in tools, f"{path}: tools exclude {sorted(must_not)} and '*'")
    return fm


def contains(path: str, needles: list[str], label: str) -> None:
    text = read(path).lower()
    missing = [n for n in needles if n.lower() not in text]
    check(bool(text) and not missing, label, f"missing in {path}: {missing}" if text else f"{path} not found")


def ci_on_main(workflow_file: str) -> None:
    check(bool(git("ls-tree", "--name-only", "origin/main", f".github/workflows/{workflow_file}")),
          f".github/workflows/{workflow_file} is merged to main on GitHub", "merge the PR, then run: git fetch")


# ---------------------------------------------------------------- phases

def phase0():
    check(sys.version_info >= (3, 10), f"Python 3.10+ (this is {sys.version.split()[0]})")
    check(sys.prefix != sys.base_prefix, "running from the .venv interpreter", "use .venv\\Scripts\\python.exe, not plain python")
    check(subprocess.run([sys.executable, "-m", "pytest", "--version"], capture_output=True).returncode == 0,
          "pytest is installed in .venv", ".venv\\Scripts\\python.exe -m pip install -r requirements-dev.txt")
    check("github.com" in git("remote", "get-url", "origin"), "git remote 'origin' points to GitHub")
    check(git("rev-parse", "--abbrev-ref", "HEAD") == "main" or bool(git("rev-parse", "origin/main")), "main branch exists on GitHub")
    passed, failed, skipped, _ = run_tests("tests")
    check(failed == 0 and skipped == 16, f"all 16 product tests are skipped (not built yet), none failed (got {passed} passed, {failed} failed, {skipped} skipped)")


def phase1():
    t = read(".github/ISSUE_TEMPLATE/agent-task.yml")
    if check(bool(t), ".github/ISSUE_TEMPLATE/agent-task.yml exists"):
        for field in ("goal", "inputs", "steps", "files", "success", "out_of_scope"):
            check(re.search(rf"^\s*id:\s*{field}\s*$", t, re.M) is not None, f"issue form has a field with id: {field}")
        check(len(re.findall(r"required:\s*true", t)) >= 5, "at least 5 fields are required: true")


def phase2():
    contains("AGENTS.md", ["## Scope", "## Plan before acting", "## When unsure", "## Definition of done", "never commit to main", "plans/"],
             "AGENTS.md has Scope, Plan before acting, When unsure and Definition of done")
    contains(".github/copilot-instructions.md", [".venv", "pytest", "AGENTS.md"], ".github/copilot-instructions.md names the test command and points to AGENTS.md")


def phase3():
    agent(".github/agents/planner.agent.md", {"read", "search"}, {"edit", "execute"})
    agent(".github/agents/implementer.agent.md", {"read", "search", "edit", "execute"}, set())
    contains(".github/agents/planner.agent.md", ["## Files to change", "## Success criteria", "## Progress", "NOT READY"],
             "planner defines the structured plan format")
    contains(".github/agents/implementer.agent.md", ["plans/", "stop"], "implementer only works from an approved plan file")


def phase4():
    plan_is_valid("plans/ingest.md", {"src/incidentd/ingest.py"})
    module_built("ingest", 4)
    plan_done("plans/ingest.md")
    scope_passes()


def phase5():
    ci_on_main("ci.yml")
    check(bool(git("ls-tree", "--name-only", "origin/main", "AGENTS.md")), "AGENTS.md and the custom agents are merged to main")
    check(bool(git("ls-tree", "--name-only", "origin/main", "plans/ingest.md")), "plans/ingest.md is merged to main", "merge the PR, then: git switch main; git pull")
    check("feature/ingest" not in git("branch", "--list", "feature/ingest"), "local branch feature/ingest is deleted", "git branch -d feature/ingest")
    check("origin/feature/ingest" not in git("branch", "-r"), "remote branch feature/ingest is deleted", "Delete branch on the PR, then: git fetch --prune")


def phase6():
    agent(".github/agents/planner.agent.md", {"read", "search"}, {"edit", "execute"})
    print("INFO  Phase 6 is a behaviour test in VS Code; there is no new file to check.")


WRITE_TOOL = re.compile(r"(^|_)(create|update|delete|merge|push|add|assign|fork|close|write|dismiss)(_|$)", re.I)


def phase7():
    raw = read(".vscode/mcp.json")
    try:
        cfg = json.loads(raw) if raw else {}
    except ValueError as exc:
        cfg = {}
        check(False, ".mcp.json is valid JSON", str(exc))
    gh = cfg.get("servers", {}).get("github-readonly", {})
    if check(bool(gh), ".vscode/mcp.json defines mcpServers.github-readonly"):
        check(gh.get("url", "").rstrip("/") == "https://api.githubcopilot.com/mcp/readonly", "server URL is the read-only GitHub endpoint .../mcp/readonly")
        tools = gh.get("headers") or []
        check(bool(tools) and "*" not in tools, f"tools allow-list is explicit ({len(tools)} tools)")
        check(not [t for t in tools if WRITE_TOOL.search(t)], "allow-list has no write tools", f"remove: {[t for t in tools if WRITE_TOOL.search(t)]}")
    agent(".github/agents/planner.agent.md", {"read", "search", "github-readonly/*"}, {"edit", "execute"})


def phase8():
    t = read(".github/workflows/copilot-setup-steps.yml")
    if check(bool(t), ".github/workflows/copilot-setup-steps.yml exists"):
        check(re.search(r"^\s{2}copilot-setup-steps:\s*$", t, re.M) is not None, "it has exactly the job name copilot-setup-steps")
        check("requirements-dev.txt" in t, "it installs requirements-dev.txt")
        m = re.search(r"timeout-minutes:\s*(\d+)", t)
        check(bool(m) and int(m.group(1)) <= 59, "timeout-minutes is set and at most 59")
        check("workflow_dispatch" in t, "it can be run by hand (workflow_dispatch) to test it")
    contains("AGENTS.md", ["## Errors and escalation", "BLOCKED"], "AGENTS.md has the escalation rule")


def phase9():
    t = read(".github/workflows/assign-to-copilot.yml")
    if check(bool(t), ".github/workflows/assign-to-copilot.yml exists"):
        check("labeled" in t and "agent-ready" in t, "it runs when the agent-ready label is added")
        check("copilot-swe-agent[bot]" in t and "agent_assignment" in t, "it assigns the issue to the Copilot cloud agent")
        check("secrets.COPILOT_ASSIGN_TOKEN" in t, "it uses the COPILOT_ASSIGN_TOKEN secret (never a token in the file)")
        check('"custom_agent": "implementer"' in t.replace("'", '"') or '"custom_agent":"implementer"' in t, "it selects the implementer custom agent")


def phase10():
    for f in ("copilot-setup-steps.yml", "assign-to-copilot.yml"):
        ci_on_main(f)
    check(bool(git("ls-tree", "--name-only", "origin/main", ".github/agents/implementer.agent.md")), "custom agents are on main (the cloud agent reads them from the default branch)")
    module_built("classify", 2)


def phase11():
    contains("AGENTS.md", ["## Memory and state", "## Progress", "## Decisions", "resume", "secrets"], "AGENTS.md has the Memory and state rules")


def phase12():
    plan_is_valid("plans/route.md", {"src/incidentd/route.py"})
    module_built("route", 1)
    plan_done("plans/route.md")
    scope_passes()


def phase13():
    plan_is_valid("plans/redact.md", {"src/incidentd/redact.py"})
    module_built("redact", 3)
    plan_done("plans/redact.md")
    scope_passes()


def phase14():
    t = read(".github/instructions/redact.instructions.md")
    if check(bool(t), ".github/instructions/redact.instructions.md exists"):
        check(re.search(r"^applyTo:\s*['\"]?src/incidentd/redact\.py", t, re.M) is not None, "applyTo targets src/incidentd/redact.py")
        check("pii-redaction.spec.md" in t, "it tells the agent to read the redaction spec")
    module_built("redact", 3)


def phase15():
    module_built("api", 3)
    module_built("export", 3)
    log = read("CHANGELOG.md")
    check(len(re.findall(r"^- ", log, re.M)) >= 2, "CHANGELOG.md has an entry from each parallel agent")
    contains("AGENTS.md", ["## Multi-agent work", "CHANGELOG.md"], "AGENTS.md has the multi-agent rules")


def phase16():
    check(not os.path.exists(".github/agents/reviewer.agent.md"), "the reviewer agent is retired (file removed on main)")
    check("reviewer" in git("log", "--oneline", "--all", "--", ".github/agents/reviewer.agent.md").lower() or
          bool(git("log", "--oneline", "--", ".github/agents/reviewer.agent.md")),
          "git history still shows the reviewer agent (audit trail kept)")
    check("retire" in read("CHANGELOG.md").lower(), "CHANGELOG.md records the retirement")


def phase17():
    contains("AGENTS.md", ["## Autonomy levels", "L1", "L2", "L3", "redact.py", ".github/"], "AGENTS.md has the autonomy levels table")


def phase18():
    owners = read(".github/CODEOWNERS")
    if check(bool(owners), ".github/CODEOWNERS exists"):
        check("YOUR-USERNAME" not in owners, "CODEOWNERS uses your real GitHub username")
        for p in ("/.github/", "/AGENTS.md", "/src/incidentd/redact.py"):
            check(re.search(rf"^{re.escape(p)}\s+@\S+", owners, re.M) is not None, f"CODEOWNERS protects {p}")
        check(not re.search(r"^\*\s+@", owners, re.M), "CODEOWNERS does not require review for every file (velocity)")
    hooks = read(".github/hooks/policy.json")
    try:
        hj = json.loads(hooks) if hooks else {}
    except ValueError:
        hj = {}
    check(bool(hj.get("hooks", {}).get("preToolUse")), ".github/hooks/policy.json defines a preToolUse hook")
    if os.path.exists(".github/hooks/policy.py"):
        def decide(payload: dict) -> str:
            p = subprocess.run([sys.executable, ".github/hooks/policy.py"], input=json.dumps(payload), capture_output=True, text=True)
            return "deny" if '"deny"' in p.stdout else "allow"
        check(decide({"toolName": "bash", "toolArgs": {"command": "git push --force origin main"}}) == "deny", "policy denies a force push")
        check(decide({"toolName": "edit", "toolArgs": {"path": ".github/workflows/ci.yml"}}) == "deny", "policy denies an agent edit under .github/")
        check(decide({"toolName": "bash", "toolArgs": {"command": "python -m pytest -q"}}) == "allow", "policy allows running the tests")
        check(decide({"toolName": "edit", "toolArgs": {"path": "src/incidentd/api.py"}}) == "allow", "policy allows normal product edits")
    else:
        check(False, ".github/hooks/policy.py exists")
    d = read(".github/workflows/deploy.yml")
    check("environment: production" in d and "workflow_dispatch" in d, ".github/workflows/deploy.yml uses the protected production environment")
    for module, n in (("ingest", 4), ("classify", 2), ("redact", 3), ("route", 1), ("api", 3), ("export", 3)):
        module_built(module, n)


PHASES = {i: globals()[f"phase{i}"] for i in range(19)}

if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isdigit() or int(sys.argv[1]) not in PHASES:
        print("usage: python scripts/labcheck.py <phase number 0-18>")
        sys.exit(2)
    n = int(sys.argv[1])
    print(f"Lab check for Phase {n}\n")
    PHASES[n]()
    failed = RESULTS.count(False)
    print(f"\n{'ALL PASS' if not failed else str(failed) + ' FAIL'}: Phase {n}")
    sys.exit(1 if failed else 0)
