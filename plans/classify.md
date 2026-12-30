# Plan: incident severity classification

## Goal
Assign each incident the highest severity matching its title or description.

## Inputs
- `specs/product/severity-matrix.spec.md`
- `src/incidentd/models.py`
- `src/incidentd/classify.py`

## Steps
1. Implement case-insensitive keyword matching in severity order.
2. Verify each trigger, priority, and default behavior.
3. Run the targeted tests and scope check.

## Files to change
- `src/incidentd/classify.py`

## Success criteria
- `python -m pytest -q tests/test_classify.py`: 2 passed, 0 skipped
- `python scripts/check_scope.py` prints PASS

## Risks and open questions
- None.

## Progress
- [x] Step 1
- [x] Step 2
- [x] Step 3

## Decisions
- Check tiers in severity order and default to SEV4.
- Match keywords as case-insensitive substrings across title and description.
