from __future__ import annotations

from dataclasses import dataclass

from netperfmon.models import Status


@dataclass(frozen=True)
class VoipScore:
    latency_ms: float
    jitter_ms: float
    packet_loss: float
    r_factor: float
    mos: float
    status: Status


def estimate_mos(latency_ms: float, jitter_ms: float, packet_loss: float, target_mos: float = 4.1) -> VoipScore:
    """Estimate voice quality using a simplified E-model inspired score.

    This is designed for monitoring triage, not telecom billing certification.
    Inputs:
    - latency_ms: one-way latency estimate
    - jitter_ms: packet delay variation
    - packet_loss: percentage packet loss, e.g. 1.2 means 1.2%
    """
    if min(latency_ms, jitter_ms, packet_loss) < 0:
        raise ValueError("latency, jitter, and packet loss must be non-negative")

    impairment_delay = max(0.0, (latency_ms - 100) * 0.03) + jitter_ms * 0.08
    impairment_loss = packet_loss * 4.5
    r_factor = max(0.0, min(100.0, 94.2 - impairment_delay - impairment_loss))

    # ITU-T E-model commonly maps R to MOS with a cubic relationship. This simplified
    # form keeps the same shape and clamps to the practical voice-quality range.
    mos = 1 + 0.035 * r_factor + 7e-6 * r_factor * (r_factor - 60) * (100 - r_factor)
    mos = max(1.0, min(4.5, mos))

    if mos >= target_mos:
        status = Status.OK
    elif mos >= target_mos - 0.25:
        status = Status.WARNING
    else:
        status = Status.BREACH

    return VoipScore(
        latency_ms=latency_ms,
        jitter_ms=jitter_ms,
        packet_loss=packet_loss,
        r_factor=round(r_factor, 2),
        mos=round(mos, 2),
        status=status,
    )
