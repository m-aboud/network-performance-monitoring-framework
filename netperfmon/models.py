from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any


class Status(str, Enum):
    OK = "OK"
    WARNING = "WARNING"
    BREACH = "BREACH"


class Severity(str, Enum):
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"


@dataclass(frozen=True)
class NetworkEvent:
    timestamp: datetime
    site: str
    event_type: str
    device: str
    metric: str
    value: float | str
    labels: dict[str, str] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, item: dict[str, Any]) -> "NetworkEvent":
        return cls(
            timestamp=datetime.fromisoformat(item["timestamp"].replace("Z", "+00:00")),
            site=item["site"],
            event_type=item["event_type"],
            device=item["device"],
            metric=item["metric"],
            value=item["value"],
            labels=dict(item.get("labels", {})),
        )


@dataclass(frozen=True)
class Alert:
    name: str
    site: str
    device: str
    severity: Severity
    summary: str
    timestamp: datetime
    labels: dict[str, str] = field(default_factory=dict)

    def fingerprint(self) -> str:
        """Stable identity used to group duplicate alerts."""
        important_labels = {
            key: value
            for key, value in sorted(self.labels.items())
            if key in {"service", "slo", "policy", "peer", "interface", "site"}
        }
        raw = "|".join(
            [
                self.name,
                self.site,
                self.device,
                self.severity.value,
                *[f"{k}={v}" for k, v in important_labels.items()],
            ]
        )
        return raw.lower()


@dataclass(frozen=True)
class SloResult:
    name: str
    target: float
    current: float
    status: Status
    error_budget_remaining: float
    details: str
