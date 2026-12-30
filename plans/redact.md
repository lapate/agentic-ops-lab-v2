# Plan: Build redact

## Goal
Mask email addresses, US SSNs, and US phone numbers from incident text in compliance-sensitive, deterministic order.

## Inputs
- `specs/product/pii-redaction.spec.md`
- `src/incidentd/redact.py`
- `src/incidentd/ingest.py`
- `tests/test_redact.py`
- GitHub issue #10
- `AGENTS.md`

## Steps
1. Add standard-library `re` patterns for emails, US SSNs, and supported US phone formats.
2. Implement `redact_pii` so replacements occur in email, SSN, then phone order and preserve idempotence.
3. Run the redact tests twice if needed to verify stable output and run the drift check.

## Files to change
- `src/incidentd/redact.py`

## Success criteria
- `.venv\Scripts\python.exe -m pytest -q tests\test_redact.py`: 3 passed, 0 skipped
- `.venv\Scripts\python.exe scripts\check_scope.py` prints PASS
- Repeated redaction produces the same text and introduces no code scanning alerts

## Risks and open questions
- None

## Progress
- [x] Step 1
- [x] Step 2
- [x] Step 3

## Decisions
- Added module-level email, SSN, and US phone regular expressions using only the standard library.
- Implemented substitutions in email, SSN, then phone order to match the compliance contract.
- Verified 3 redact tests pass and repeated redaction is idempotent.