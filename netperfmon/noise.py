from __future__ import annotations

from dataclasses import dataclass
from datetime import timedelta

from netperfmon.models import Alert


@dataclass(frozen=True)
class NoiseReductionReport:
    original_count: int
    deduplicated_count: int
    reduction_percentage: float
    suppressed_count: int


def deduplicate_alerts(alerts: list[Alert], window_minutes: int = 15) -> tuple[list[Alert], NoiseReductionReport]:
    """Suppress duplicate alerts with the same fingerprint inside a time window."""
    if window_minutes <= 0:
        raise ValueError("window_minutes must be positive")

    window = timedelta(minutes=window_minutes)
    kept: list[Alert] = []
    last_seen: dict[str, Alert] = {}
    suppressed = 0

    for alert in sorted(alerts, key=lambda item: item.timestamp):
        fp = alert.fingerprint()
        previous = last_seen.get(fp)
        if previous and alert.timestamp - previous.timestamp <= window:
            suppressed += 1
            continue
        kept.append(alert)
        last_seen[fp] = alert

    original = len(alerts)
    deduped = len(kept)
    reduction = 0.0 if original == 0 else round(((original - deduped) / original) * 100, 2)
    return kept, NoiseReductionReport(
        original_count=original,
        deduplicated_count=deduped,
        reduction_percentage=reduction,
        suppressed_count=suppressed,
    )
