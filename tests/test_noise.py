from datetime import datetime, timezone

from netperfmon.models import Alert, Severity
from netperfmon.noise import deduplicate_alerts


def test_deduplicate_alerts() -> None:
    base = datetime(2026, 7, 8, 10, 0, tzinfo=timezone.utc)
    alerts = [
        Alert("A", "HQ", "r1", Severity.WARNING, "x", base, {"site": "HQ", "interface": "g1"}),
        Alert("A", "HQ", "r1", Severity.WARNING, "x", base.replace(minute=5), {"site": "HQ", "interface": "g1"}),
        Alert("A", "HQ", "r1", Severity.WARNING, "x", base.replace(minute=20), {"site": "HQ", "interface": "g1"}),
    ]
    kept, report = deduplicate_alerts(alerts, window_minutes=15)
    assert len(kept) == 2
    assert report.suppressed_count == 1
    assert report.reduction_percentage == 33.33
