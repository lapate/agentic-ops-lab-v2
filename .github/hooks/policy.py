"""preToolUse hook: block agent actions that break repository policy.

Copilot runs this before every tool call (VS Code, Copilot CLI and the cloud agent)
and sends the call as JSON on stdin, for example
    {"toolName": "bash", "toolArgs": {"command": "git push --force"}}
Printing {"permissionDecision": "deny", ...} blocks the call. Printing nothing allows it.
"""

import json
import re
import sys

SHELL_TOOLS = re.compile(r"bash|powershell|shell|execute|terminal|command", re.I)
EDIT_TOOLS = re.compile(r"edit|create|write|replace|delete|move|rename", re.I)

BLOCKED_COMMANDS = [
    (re.compile(r"git\s+push\b.*(--force|\s-f\b)"), "force push rewrites shared history"),
    (re.compile(r"git\s+push\b.*\bmain\b"), "agents never push to main; open a pull request"),
    (re.compile(r"git\s+reset\s+--hard"), "hard reset discards work"),
    (re.compile(r"rm\s+-(rf|fr)\b|Remove-Item\b.*-Recurse", re.I), "recursive delete is irreversible"),
]
PROTECTED_PATHS = [
    (re.compile(r"(^|[\"'\s/])\.github/"), ".github/ is L3: humans change CI, agents and policy"),
    (re.compile(r"src/incidentd/redact\.py"), "redact.py handles personal data (L3)"),
    (re.compile(r"(^|[\"'\s/])AGENTS\.md"), "AGENTS.md is L3: humans change agent rules"),
]


def decide(call: dict) -> tuple[str, str]:
    tool = str(call.get("toolName") or call.get("tool_name") or "")
    args = call.get("toolArgs", call.get("tool_input", ""))
    text = args if isinstance(args, str) else json.dumps(args)
    text = re.sub(r"/+", "/", text.replace("\\", "/"))  # Windows paths -> single forward slashes
    if SHELL_TOOLS.search(tool):
        for pattern, reason in BLOCKED_COMMANDS:
            if pattern.search(text):
                return "deny", reason
    if EDIT_TOOLS.search(tool):
        for pattern, reason in PROTECTED_PATHS:
            if pattern.search(text):
                return "deny", reason
    return "allow", ""


def main() -> None:
    try:
        call = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        return  # unreadable input: allow, and let the normal approval prompt decide
    decision, reason = decide(call)
    if decision == "deny":
        print(json.dumps({"permissionDecision": "deny", "permissionDecisionReason": f"Blocked by repository policy: {reason}"}))


if __name__ == "__main__":
    main()