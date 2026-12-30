from src.incidentd.export import to_csv
from src.incidentd.models import Incident, Severity, Status
from tests.helpers import skip_until_built

pytestmark = skip_until_built(to_csv, "export")


def test_header_only_for_empty_list():
    assert to_csv([]) == "id,severity,assignee,status,title\n"


def test_spec_example_quotes_commas():
    inc = Incident(id="abc", source="s", title="DB down, prod", description="d", reporter="r",
                   severity=Severity.SEV1, status=Status.ASSIGNED, assignee="oncall-primary")
    assert to_csv([inc]) == 'id,severity,assignee,status,title\nabc,SEV1,oncall-primary,assigned,"DB down, prod"\n'


def test_missing_assignee_is_blank():
    inc = Incident(id="x", source="s", title="t", description="d", reporter="r")
    assert to_csv([inc]).splitlines()[1] == "x,SEV4,,new,t"
