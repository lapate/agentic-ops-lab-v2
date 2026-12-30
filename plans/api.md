# Plan: Build Store (#16)

## Goal
Implement the in-memory incident Store pipeline, lookup, filtering, and pagination.

## Inputs
- `AGENTS.md`
- `specs/product/api.spec.md`
- `specs/product/incident-service.spec.md`
- `src/incidentd/api.py` and pipeline modules
- `tests/test_api.py`

## Steps
1. Implement incident creation with normalization, idempotency, redaction, classification, routing, and storage.
2. Implement lookup and severity-filtered listing ordered by ID with offset/limit pagination.
3. Add the issue outcome under `## Unreleased` in `CHANGELOG.md`.
4. Run the API tests and scope check.

## Files to change
- `src/incidentd/api.py`
- `CHANGELOG.md`

## Success criteria
- `python -m pytest -q tests/test_api.py`: 3 passed, 0 skipped
- `python scripts/check_scope.py` prints PASS

## Risks and open questions
- None.

## Progress
- [x] Step 1
- [x] Step 2
- [x] Step 3
- [x] Step 4

## Decisions
- Return the stored object before processing duplicates to preserve idempotency.
- Filter and order incidents before slicing to make pagination deterministic.
- Fetch missing Git history for the scope check because the clone was shallow.
