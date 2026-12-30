"""Route — NOT BUILT YET. Implement per specs/product/incident-service.spec.md."""

from __future__ import annotations

from .models import Incident  # noqa: F401


def route(incident: Incident) -> str:
    """Return the assignee for an incident's severity per the routing table."""
    raise NotImplementedError
