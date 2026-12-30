"""Validate and normalize incoming incident payloads."""

from __future__ import annotations

import hashlib

from .models import Incident, ValidationError

REQUIRED_FIELDS = ("source", "title", "description", "reporter")


def idempotency_key(raw: dict) -> str:
    """Return a stable 16-char key from source+title+reporter (case-insensitive)."""
    key_material = "".join(
        raw[field].strip().lower() for field in ("source", "title", "reporter")
    )
    return hashlib.sha256(key_material.encode("utf-8")).hexdigest()[:16]


def normalize(raw: dict) -> Incident:
    """Validate required fields (raise ValidationError if missing/blank) and
    return a normalized Incident with an idempotency-key id."""
    normalized = {}
    for field in REQUIRED_FIELDS:
        value = raw.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValidationError(f"Missing or blank required field: {field}")
        normalized[field] = value.strip()

    return Incident(id=idempotency_key(normalized), **normalized)
