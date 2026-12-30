# Plan: Build route

## Goal
Assign every incident to the assignee matching its severity.

## Inputs
- `specs/product/incident-service.spec.md` (Route section)
- `src/incidentd/models.py`
- `src/incidentd/route.py`
- `AGENTS.md`

## Steps
1. Add a routing table mapping each Severity value to its assignee.
2. Implement the route function using the routing table.
3. Run the route tests and drift check.

## Files to change
- `src/incidentd/route.py`
- `AGENTS.md`

## Success criteria
- `.venv\Scripts\python.exe -m pytest -q tests\test_route.py`: 1 passed, 0 skipped
- `.venv\Scripts\python.exe scripts\check_scope.py` prints PASS

## Risks and open questions
- None

## Progress
- [x] Step 1
- [x] Step 2
- [x] Step 3

## Decisions
- Added a module-level routing table keyed by Severity.
- Updated scope to include the existing branch-level AGENTS.md change for drift validation.