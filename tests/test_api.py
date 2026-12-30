from src.incidentd.api import Store
from src.incidentd.models import Severity, Status
from tests.helpers import skip_until_built

pytestmark = skip_until_built(Store.create_incident, "api")


def test_create_runs_full_pipeline():
    store = Store()
    inc = store.create_incident({
        "source": "pagerduty",
        "title": "Prod outage",
        "description": "users report breach; contact a@b.com 415-555-1234",
        "reporter": "sam",
    })
    assert inc.severity == Severity.SEV1
    assert inc.assignee == "oncall-primary"
    assert inc.status == Status.ASSIGNED
    assert "a@b.com" not in inc.description and "[EMAIL]" in inc.description
    assert store.get_incident(inc.id) is inc


def test_create_is_idempotent():
    store = Store()
    payload = {"source": "pd", "title": "DB down", "description": "db is down", "reporter": "sam"}
    assert store.create_incident(payload).id == store.create_incident(payload).id
    assert len(store.list_incidents()) == 1


def test_list_filter_and_pagination():
    store = Store()
    for i in range(5):
        store.create_incident({"source": "s", "title": f"warning {i}", "description": "minor", "reporter": f"r{i}"})
    page = store.list_incidents(severity=Severity.SEV3, limit=2, offset=0)
    assert len(page) == 2 and all(i.severity == Severity.SEV3 for i in page)
