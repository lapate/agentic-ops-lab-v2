# agentic-ops-lab

A small incident service (`incidentd`) that AI agents build while you configure,
supervise and govern them. Used by the GH-600 Complete Lab.

| Path | What it is | Who reads it |
|---|---|---|
| `specs/product/` | What each module must do | Agents (input to every task) |
| `src/incidentd/` | The service. Starts as stubs that raise `NotImplementedError` | Agents build it |
| `tests/` | Tests for each module. They skip until the module is built | CI, agents, you |
| `.github/copilot-instructions.md` | Build and test facts | Copilot (VS Code and GitHub) |
| `.github/workflows/ci.yml` | Tests + drift check on every PR | GitHub Actions |
| `scripts/check_scope.py` | Drift check: changed files must be in the plan | CI, agents, you |
| `scripts/check_overlap.py` | Finds files changed by more than one agent branch | You |
| `scripts/labcheck.py` | Checks each lab phase | You |

You add the rest during the lab: `AGENTS.md`, custom agents, MCP configuration,
setup steps, hooks, CODEOWNERS and more.

Run the tests (Windows): `.venv\Scripts\python.exe -m pytest -q -rs`
