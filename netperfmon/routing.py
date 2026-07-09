from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from datetime import timedelta

from netperfmon.models import NetworkEvent, Status


@dataclass(frozen=True)
class RoutingInstability:
    site: str
    device: str
    peer: str
    flaps: int
    window_minutes: int
    status: Status
    summary: str


def detect_route_flaps(
    events: list[NetworkEvent],
    window_minutes: int = 30,
    flap_threshold: int = 3,
) -> list[RoutingInstability]:
    """Detect repeated BGP/route adjacency changes in a rolling window."""
    route_events = [e for e in events if e.event_type in {"bgp_state_change", "route_change"}]
    route_events.sort(key=lambda item: item.timestamp)

    grouped: dict[tuple[str, str, str], list[NetworkEvent]] = defaultdict(list)
    for event in route_events:
        peer = event.labels.get("peer", "unknown-peer")
        grouped[(event.site, event.device, peer)].append(event)

    findings: list[RoutingInstability] = []
    window = timedelta(minutes=window_minutes)

    for (site, device, peer), items in grouped.items():
        max_flaps = 0
        for idx, event in enumerate(items):
            count = sum(1 for candidate in items[idx:] if candidate.timestamp - event.timestamp <= window)
            max_flaps = max(max_flaps, count)
        if max_flaps >= flap_threshold:
            status = Status.BREACH
        elif max_flaps == flap_threshold - 1:
            status = Status.WARNING
        else:
            status = Status.OK
        findings.append(
            RoutingInstability(
                site=site,
                device=device,
                peer=peer,
                flaps=max_flaps,
                window_minutes=window_minutes,
                status=status,
                summary=f"{site}/{device}/{peer}: {max_flaps} route events in {window_minutes}m",
            )
        )
    return findings
