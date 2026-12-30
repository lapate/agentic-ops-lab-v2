"""Export — NOT BUILT YET. Implement per specs/product/export.spec.md."""

from __future__ import annotations

from typing import List

from .models import Incident  # noqa: F401


def to_csv(incidents: List[Incident]) -> str:
    """Return the incidents as CSV text with the header id,severity,assignee,status,title."""
    raise NotImplementedError
