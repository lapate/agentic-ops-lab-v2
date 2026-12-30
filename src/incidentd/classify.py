"""Classify — NOT BUILT YET. Implement per specs/product/severity-matrix.spec.md."""

from __future__ import annotations

from .models import Incident, Severity  # noqa: F401


def assign_severity(incident: Incident) -> Severity:
    """Return the severity for an incident from its title + description per the
    severity matrix. Highest matching tier wins; default SEV4."""
    raise NotImplementedError
