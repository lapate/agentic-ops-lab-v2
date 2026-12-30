"""Route — NOT BUILT YET. Implement per specs/product/incident-service.spec.md."""

from __future__ import annotations

from .models import Incident, Severity  # noqa: F401


ROUTING_TABLE = {
    Severity.SEV1: "oncall-primary",
    Severity.SEV2: "oncall-secondary",
    Severity.SEV3: "team-triage",
    Severity.SEV4: "backlog",
}


def route(incident: Incident) -> str:
    """Return the assignee for an incident's severity per the routing table."""
    return ROUTING_TABLE[incident.severity]
