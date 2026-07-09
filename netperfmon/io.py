from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml

from netperfmon.models import Alert, NetworkEvent, Severity


def load_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def load_yaml(path: str | Path) -> Any:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def load_events(path: str | Path) -> list[NetworkEvent]:
    return [NetworkEvent.from_dict(item) for item in load_json(path)]


def alerts_from_events(events: list[NetworkEvent]) -> list[Alert]:
    alerts: list[Alert] = []
    for event in events:
        if event.event_type not in {"alert", "bgp_state_change", "voip_degradation", "policy_violation"}:
            continue
        severity = Severity(event.labels.get("severity", "warning"))
        alerts.append(
            Alert(
                name=event.labels.get("alert", event.event_type),
                site=event.site,
                device=event.device,
                severity=severity,
                summary=event.labels.get("summary", f"{event.metric}={event.value}"),
                timestamp=event.timestamp,
                labels={**event.labels, "site": event.site},
            )
        )
    return alerts
