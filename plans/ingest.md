# Plan: incoming-payload-ingest

## Goal
Validate and normalize incoming payloads into `Incident` objects with stable IDs.

## Inputs
- `specs/product/incident-service.spec.md` (Ingest section)
- `src/incidentd/models.py`
- `src/incidentd/ingest.py`
- `AGENTS.md`

## Steps
1. Implement a deterministic 16-character hexadecimal key from the stripped, lowercase `source`, `title`, and `reporter`.
2. Validate required fields and return an `Incident` with trimmed values and the generated key as its ID.
3. Run the targeted tests and scope check.

## Files to change
- `src/incidentd/ingest.py`

## Success criteria
- `.venv\Scripts\python.exe -m pytest -q tests\test_ingest.py`: 4 passed, 0 skipped
- `scripts/check_scope.py` prints PASS

## Risks and open questions
- None

## Progress
- [x] Step 1
- [x] Step 2
- [x] Step 3

## Decisions
- Use SHA-256 over the concatenated normalized key fields, truncated to the first 16 hexadecimal characters.