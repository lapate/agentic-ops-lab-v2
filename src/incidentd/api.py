"""API — NOT BUILT YET. Implement per specs/product/api.spec.md.

Wire the pipeline: create -> normalize -> redact -> classify -> route -> store
(idempotent). Stdlib only.
"""

from __future__ import annotations

from typing import List, Optional

from .models import Incident, Severity  # noqa: F401


class Store:
    def __init__(self) -> None:
        self._by_id: dict = {}

    def create_incident(self, payload: dict) -> Incident:
        """Run the full pipeline and store the incident (idempotent by id)."""
        raise NotImplementedError

    def get_incident(self, incident_id: str) -> Optional[Incident]:
        raise NotImplementedError

    def list_incidents(self, *, severity: Optional[Severity] = None, limit: int = 50, offset: int = 0) -> List[Incident]:
        raise NotImplementedError
