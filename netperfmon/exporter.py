from __future__ import annotations

import time
from pathlib import Path

from prometheus_client import Gauge, start_http_server

from netperfmon.firewall import evaluate_firewall_compliance
from netperfmon.io import alerts_from_events, load_events, load_json, load_yaml
from netperfmon.noise import deduplicate_alerts
from netperfmon.routing import detect_route_flaps
from netperfmon.slo import availability_from_bad_minutes
from netperfmon.voip import estimate_mos

routing_stability = Gauge("network_routing_stability_percent", "Routing stability percentage", ["site"])
voip_mos = Gauge("network_voip_mos", "Estimated VoIP MOS score", ["site"])
firewall_compliance = Gauge("network_firewall_policy_compliance_percent", "Firewall compliance", ["site"])
alert_noise_reduction = Gauge("network_alert_noise_reduction_percent", "Alert deduplication reduction")
route_flaps = Gauge("network_route_flaps_total", "Detected route flaps", ["site", "device", "peer"])


def publish_once(events_path: Path, firewall_logs_path: Path | None = None, policy_path: Path | None = None) -> None:
    events = load_events(events_path)
    findings = detect_route_flaps(events)
    for finding in findings:
        route_flaps.labels(finding.site, finding.device, finding.peer).set(finding.flaps)
        stability = availability_from_bad_minutes(24 * 60, min(finding.flaps * 2, 24 * 60))
        routing_stability.labels(finding.site).set(stability)

    voip_events = [e for e in events if e.event_type == "voip_degradation"]
    for event in voip_events:
        score = estimate_mos(
            latency_ms=float(event.labels.get("latency_ms", event.value)),
            jitter_ms=float(event.labels.get("jitter_ms", 0)),
            packet_loss=float(event.labels.get("packet_loss", 0)),
        )
        voip_mos.labels(event.site).set(score.mos)

    alerts = alerts_from_events(events)
    _, report = deduplicate_alerts(alerts)
    alert_noise_reduction.set(report.reduction_percentage)

    if firewall_logs_path and policy_path:
        logs = load_json(firewall_logs_path)
        policy = load_yaml(policy_path)
        compliance = evaluate_firewall_compliance(logs, policy)
        firewall_compliance.labels("global").set(compliance.compliance_percentage)


def serve(events_path: Path, port: int, interval_seconds: int) -> None:
    start_http_server(port)
    while True:
        publish_once(events_path)
        time.sleep(interval_seconds)
