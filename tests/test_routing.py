from netperfmon.io import load_events
from netperfmon.models import Status
from netperfmon.routing import detect_route_flaps


def test_detect_route_flaps() -> None:
    findings = detect_route_flaps(load_events("data/demo_events.json"), flap_threshold=3)
    assert findings
    assert any(item.status == Status.BREACH for item in findings)
