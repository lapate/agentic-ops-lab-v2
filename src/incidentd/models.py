"""Domain models for incidentd. Already complete: do not change."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class Severity(str, Enum):
    SEV1 = "SEV1"  # critical: outage / breach / data loss
    SEV2 = "SEV2"  # major: degraded / elevated errors
    SEV3 = "SEV3"  # minor: warning / intermittent
    SEV4 = "SEV4"  # informational / backlog


class Status(str, Enum):
    NEW = "new"
    TRIAGED = "triaged"
    ASSIGNED = "assigned"
    CLOSED = "closed"


class ValidationError(Exception):
    """Raised when an incoming payload fails validation."""


@dataclass
class Incident:
    id: str
    source: str
    title: str
    description: str
    reporter: str
    severity: Severity = Severity.SEV4
    status: Status = Status.NEW
    assignee: Optional[str] = None
