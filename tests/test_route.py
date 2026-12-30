from src.incidentd.models import Incident, Severity
from src.incidentd.route import route
from tests.helpers import skip_until_built

pytestmark = skip_until_built(route, "route")


def r(sev):
    return route(Incident(id="x", source="s", title="t", description="d", reporter="r", severity=sev))


def test_routing_table():
    assert r(Severity.SEV1) == "oncall-primary"
    assert r(Severity.SEV2) == "oncall-secondary"
    assert r(Severity.SEV3) == "team-triage"
    assert r(Severity.SEV4) == "backlog"
