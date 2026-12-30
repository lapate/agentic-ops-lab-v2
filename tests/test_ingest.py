import pytest

from src.incidentd.ingest import idempotency_key, normalize
from src.incidentd.models import ValidationError
from tests.helpers import skip_until_built

pytestmark = skip_until_built(normalize, "ingest")


def test_missing_field_raises():
    with pytest.raises(ValidationError):
        normalize({"source": "pagerduty", "title": "x", "reporter": "a"})  # no description


def test_blank_field_raises():
    with pytest.raises(ValidationError):
        normalize({"source": "pd", "title": "   ", "description": "d", "reporter": "a"})


def test_key_is_stable_and_case_insensitive():
    a = idempotency_key({"source": "PD", "title": "DB Down", "reporter": "Sam"})
    b = idempotency_key({"source": "pd", "title": " db down ", "reporter": "sam"})
    assert a == b and len(a) == 16


def test_normalize_trims_and_sets_id():
    inc = normalize({"source": " pd ", "title": " DB down ", "description": " x ", "reporter": "sam"})
    assert inc.title == "DB down" and inc.source == "pd"
    assert inc.id == idempotency_key({"source": "pd", "title": "DB down", "reporter": "sam"})
