"""Export incidents as CSV."""

from __future__ import annotations

import csv
import io
from typing import List

from .models import Incident


def to_csv(incidents: List[Incident]) -> str:
    """Return the incidents as CSV text with the header id,severity,assignee,status,title."""
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("id", "severity", "assignee", "status", "title"))
    for incident in incidents:
        writer.writerow(
            (incident.id, incident.severity.value, incident.assignee,
             incident.status.value, incident.title)
        )
    return output.getvalue()
