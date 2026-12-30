"""Compliance-sensitive masking of PII from incident text."""

from __future__ import annotations

import re


EMAIL_PATTERN = re.compile(
    r"(?<![A-Za-z0-9.!#$%&'*+/=?^_`{|}~-])[A-Za-z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)
SSN_PATTERN = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
PHONE_PATTERN = re.compile(
    r"(?<!\d)(?:\+?1[\s.-]*)?"
    r"(?:\(\s*\d{3}\s*\)|\d{3})[\s.-]*"
    r"\d{3}[\s.-]*\d{4}(?!\d)",
)


def redact_pii(text: str) -> str:
    """Return text with emails -> [EMAIL], SSNs -> [SSN], phones -> [PHONE]."""
    text = EMAIL_PATTERN.sub("[EMAIL]", text)
    text = SSN_PATTERN.sub("[SSN]", text)
    return PHONE_PATTERN.sub("[PHONE]", text)
