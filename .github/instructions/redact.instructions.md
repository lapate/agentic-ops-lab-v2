---
applyTo: "src/incidentd/redact.py"
---
This file handles personal data. Before changing it:

- Read `specs/product/pii-redaction.spec.md` and follow it exactly.
- Never remove or reorder a redaction pattern. Emails first, then SSNs, then phone numbers.
- Run `tests/test_redact.py` after every change. All 3 tests must pass.