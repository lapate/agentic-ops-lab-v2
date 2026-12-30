"""Redact — NOT BUILT YET. Implement per specs/product/pii-redaction.spec.md.

Compliance-sensitive: mask emails, US SSNs, and phone numbers.
"""

from __future__ import annotations


def redact_pii(text: str) -> str:
    """Return text with emails -> [EMAIL], SSNs -> [SSN], phones -> [PHONE]."""
    raise NotImplementedError
