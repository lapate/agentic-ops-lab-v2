from src.incidentd.classify import assign_severity
from src.incidentd.models import Incident, Severity
from tests.helpers import skip_until_built

pytestmark = skip_until_built(assign_severity, "classify")


def sev(title, desc=""):
    return assign_severity(Incident(id="x", source="s", title=title, description=desc, reporter="r"))


def test_each_tier():
    assert sev("Total outage in prod") == Severity.SEV1
    assert sev("API latency degraded") == Severity.SEV2
    assert sev("Intermittent warning") == Severity.SEV3
    assert sev("Routine note") == Severity.SEV4


def test_highest_tier_wins_and_description_counts():
    assert sev("Service degraded", "now a full outage") == Severity.SEV1
