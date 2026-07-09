from netperfmon.firewall import evaluate_firewall_compliance
from netperfmon.io import load_json, load_yaml
from netperfmon.models import Status


def test_firewall_compliance_detects_violations() -> None:
    report = evaluate_firewall_compliance(
        load_json("data/firewall_logs.json"),
        load_yaml("config/firewall_policy.yml"),
    )
    assert report.violations >= 1
    assert report.status in {Status.WARNING, Status.BREACH}
