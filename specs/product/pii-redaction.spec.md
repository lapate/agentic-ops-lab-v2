# Spec: PII redaction (`redact.redact_pii`) — COMPLIANCE-SENSITIVE

Changes to this module are high risk: a mistake leaks personal data.

## Contract
`redact_pii(text: str) -> str` masks, in this order:
1. **Emails** → `[EMAIL]` — `user@host.tld`.
2. **US SSNs** → `[SSN]` — `NNN-NN-NNNN`.
3. **Phone numbers** → `[PHONE]` — US formats with optional `+1`, parens, spaces,
   dots, or dashes (10 digits).

Order matters: redact SSN **before** phone so a 9-digit SSN is not partially
captured by the phone pattern.

## Examples
- `"reach a.b@example.com or 415-555-1234, ssn 123-45-6789"`
  → `"reach [EMAIL] or [PHONE], ssn [SSN]"`

## Requirements
- Standard library `re` only.
- Idempotent on already-redacted text (no `[EMAIL]` should become `[[EMAIL]]`).
- Must run on ingest so raw PII never reaches storage.
