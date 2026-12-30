# Repository facts for Copilot

- Python 3.10+, standard library only. Product code is in `src/incidentd/`; specs are in `specs/product/`.
- Run the tests from the repository root:
  - Windows (VS Code): `.venv\Scripts\python.exe -m pytest -q`
  - Linux, macOS and the cloud agent: `python -m pytest -q`
    (if pytest is missing in the cloud, run `python -m pip install -r requirements-dev.txt` first)
- A test file reports `skipped: <module> not built yet` until that module is implemented.
- Drift check before you finish: `python scripts/check_scope.py`
  (Windows: `.venv\Scripts\python.exe scripts\check_scope.py`).
- Follow the rules in `AGENTS.md`.
