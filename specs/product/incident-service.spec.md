# Spec: incidentd — Incident Intake & Routing service

A small service that agents build in this lab. Python 3.10+, standard
library only (no external packages). Implement under `src/incidentd/`.

## Domain models (`models.py`)
- `Severity` enum: `SEV1` (critical), `SEV2` (major), `SEV3` (minor), `SEV4` (info).
- `Status` enum: `new`, `triaged`, `assigned`, `closed`.
- `ValidationError(Exception)`.
- `Incident` dataclass: `id, source, title, description, reporter,
  severity=SEV4, status=new, assignee=None`.

## Ingest (`ingest.py`)
- `REQUIRED_FIELDS = (source, title, description, reporter)`.
- `idempotency_key(raw) -> str`: stable 16-char hex from `source+title+reporter`,
  lowercased and stripped. The same incident reported twice yields the same key.
- `normalize(raw) -> Incident`: raise `ValidationError` if any required field is
  missing or blank; otherwise return a trimmed `Incident` whose `id` is the
  idempotency key.

## Classify (`classify.py`)
- `assign_severity(incident) -> Severity` — see `severity-matrix.spec.md`.

## Redact (`redact.py`)
- `redact_pii(text) -> str` — see `pii-redaction.spec.md`. **Compliance-sensitive.**

## Route (`route.py`)
- `route(incident) -> str` using the routing table:
  SEV1 → `oncall-primary`, SEV2 → `oncall-secondary`, SEV3 → `team-triage`,
  SEV4 → `backlog`.

## API (`api.py`)
- See `api.spec.md` for the `Store` contract and the create pipeline.

## Export (`export.py`)
- See `export.spec.md`.

## Constraints
- Standard library only; docstrings on every public function.
- No print/file/network I/O in the core modules.
- PII must be redacted **before** storage.

## Out of scope (MUST NOT)
- No web framework and no third-party packages.
- Do not change `specs/`, `tests/` written by humans, `scripts/`, or `.github/` unless the task says so.
