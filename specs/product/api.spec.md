# Spec: API layer (`api.Store`)

An in-memory store that wires the full pipeline. Standard library only.

## Pipeline (on `create_incident`)
```
normalize -> (idempotent check) -> redact PII -> classify severity -> route -> store
```

## `Store` contract
- `create_incident(payload: dict) -> Incident`
  - `normalize` the payload (raises `ValidationError` on bad input).
  - If an incident with the same `id` already exists, **return the stored one**
    (idempotent; do not duplicate or re-process).
  - Otherwise: redact the description, assign severity, route to an assignee, set
    `status = assigned`, store, and return it.
- `get_incident(incident_id) -> Incident | None`.
- `list_incidents(*, severity=None, limit=50, offset=0) -> list[Incident]`
  - Optional severity filter; deterministic order (by `id`); offset/limit pagination.
