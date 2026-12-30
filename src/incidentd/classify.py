"""Assign incident severity using the severity matrix."""

from __future__ import annotations

from .models import Incident, Severity


def assign_severity(incident: Incident) -> Severity:
    """Return the severity for an incident from its title + description per the
    severity matrix. Highest matching tier wins; default SEV4."""
    text = f"{incident.title} {incident.description}".lower()
    tiers = (
        (Severity.SEV1, ("outage", "down", "breach", "data loss", "security incident", "unavailable")),
        (Severity.SEV2, ("degraded", "elevated error", "partial", "latency", "high error rate")),
        (Severity.SEV3, ("warning", "intermittent", "minor", "slow")),
    )
    for severity, keywords in tiers:
        if any(keyword in text for keyword in keywords):
            return severity
    return Severity.SEV4
