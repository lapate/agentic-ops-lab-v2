from src.incidentd.redact import redact_pii
from tests.helpers import skip_until_built

pytestmark = skip_until_built(redact_pii, "redact")


def test_spec_example():
    out = redact_pii("reach a.b@example.com or 415-555-1234, ssn 123-45-6789")
    assert out == "reach [EMAIL] or [PHONE], ssn [SSN]"


def test_phone_formats():
    assert redact_pii("call (415) 555-1234") == "call [PHONE]"
    assert redact_pii("call +1 415.555.1234") == "call [PHONE]"


def test_idempotent():
    once = redact_pii("a@b.com 123-45-6789")
    assert redact_pii(once) == once
