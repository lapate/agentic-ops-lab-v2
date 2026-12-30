# AGENTS.md: rules for every agent in this repository

## Scope
- Work only in this repository, on a branch: `feature/<task>` in VS Code, `copilot/<task>` as the cloud agent. Never commit to main.
- Product code is in `src/incidentd/`. Read the module's spec in `specs/product/` before you change it.
- Change only the files listed under `## Files to change` in the approved plan. CI fails the pull request otherwise.
- Do not edit `tests/`, `specs/`, `scripts/`, `.github/` or this file.
- Standard library only. Do not add dependencies.

## Plan before acting
- No plan, no code. Work only from an approved plan file `plans/<task>.md`.
- In VS Code the Planner agent proposes the plan and a human saves it to `plans/`. Saving it is the approval.
- As the cloud agent, your first commit is `plans/<task>.md` in the format defined in `.github/agents/planner.agent.md`. The human approves it in the pull request review.

## When unsure
- If the spec is unclear or two sources disagree, stop and ask. Do not guess.

## Definition of done
- The test command in the plan's `## Success criteria` passes with 0 failed and 0 skipped for the module.
- `scripts/check_scope.py` prints PASS.
- The pull request description links the issue (`Fixes #<number>`) and lists the decisions you made.
## Errors and escalation
- If a command fails, read the error, fix the cause and run it again.
- After two failed attempts at the same step, stop. Add `BLOCKED: <step> - <what you tried> - <what you need>` under `## Progress` in the plan (and in the pull request description) and ask a human. Do not try a third approach on your own.
- Never make a failing test pass by changing, skipping or deleting the test.
## Memory and state
- The plan file is the memory for the task. Read it first when you start or resume.
- After each step, tick it under `## Progress` and add any decision under `## Decisions` as one line with its reason.
- To resume, continue from the first unticked step. Do not redo ticked steps. Do not change a recorded decision without asking.
- Keep the plan short: one line per step or decision.
- Never write secrets, tokens or personal data into plans, comments or memory.
- When the pull request merges, the plan is final. Start a new chat for the next task.
## Multi-agent work
- One task = one branch = one plan file. Do not edit another task's plan or files.
- Add one line to `CHANGELOG.md` under `## Unreleased`: `- <task>: <one-line outcome> (#<issue>)`.
## Autonomy levels
| Level | Actions | Approval |
|---|---|---|
| L1 | `plans/`, `CHANGELOG.md`, docstrings and comments | None beyond green CI |
| L2 | Code in `src/incidentd/` except `redact.py` | One human review of the pull request |
| L3 | `src/incidentd/redact.py` (personal data), `.github/**`, `AGENTS.md`, `specs/`, new dependencies, deleting files, deploying | Code owner review and explicit approval. Agents may propose L3 changes; only humans make them. |