"""Ingest — NOT BUILT YET. Implement per specs/product/incident-service.spec.md."""

from __future__ import annotations

from .models import Incident, ValidationError  # noqa: F401

REQUIRED_FIELDS = ("source", "title", "description", "reporter")


def idempotency_key(raw: dict) -> str:
    """Return a stable 16-char key from source+title+reporter (case-insensitive)."""
    raise NotImplementedError


def normalize(raw: dict) -> Incident:
    """Validate required fields (raise ValidationError if missing/blank) and
    return a normalized Incident with an idempotency-key id."""
    raise NotImplementedError
