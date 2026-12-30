# Plan: Issue #18 CSV export

## Goal
Export incidents as CSV according to the export specification.

## Inputs
- `AGENTS.md`
- `specs/product/export.spec.md`
- `src/incidentd/export.py`
- `src/incidentd/models.py`
- `tests/test_export.py`

## Steps
1. Save and obtain approval for this plan.
2. Implement the specified CSV export.
3. Add the issue #18 entry to `CHANGELOG.md`.
4. Run the export tests and manually verify ordering and quote escaping.
5. Run the scope checker.

## Files to change
- `src/incidentd/export.py`
- `CHANGELOG.md`

## Success criteria
- `python -m pytest -q tests/test_export.py`: 3 passed, 0 skipped
- `python scripts/check_scope.py` prints PASS

## Risks and open questions
- Human approval is required before implementation.

## Progress
- [x] Step 1
- [x] Step 2
- [x] Step 3
- [x] Step 4
- [x] Step 5

## Decisions
- The user approved implementation of this plan.
- Use the standard CSV writer with explicit enum values and LF line endings, as specified.
