"""In-memory incident store and intake pipeline."""

from __future__ import annotations

from typing import List, Optional

from .classify import assign_severity
from .ingest import normalize
from .models import Incident, Severity, Status
from .redact import redact_pii
from .route import route


class Store:
    def __init__(self) -> None:
        self._by_id: dict[str, Incident] = {}

    def create_incident(self, payload: dict) -> Incident:
        """Run the full pipeline and store the incident (idempotent by id)."""
        incident = normalize(payload)
        if incident.id in self._by_id:
            return self._by_id[incident.id]

        incident.description = redact_pii(incident.description)
        incident.severity = assign_severity(incident)
        incident.assignee = route(incident)
        incident.status = Status.ASSIGNED
        self._by_id[incident.id] = incident
        return incident

    def get_incident(self, incident_id: str) -> Optional[Incident]:
        raise NotImplementedError

    def list_incidents(self, *, severity: Optional[Severity] = None, limit: int = 50, offset: int = 0) -> List[Incident]:
        raise NotImplementedError
