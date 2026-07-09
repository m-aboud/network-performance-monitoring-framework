from netperfmon.models import Status
from netperfmon.voip import estimate_mos


def test_good_voip_score() -> None:
    score = estimate_mos(latency_ms=50, jitter_ms=5, packet_loss=0.1)
    assert score.mos >= 4.1
    assert score.status == Status.OK


def test_bad_voip_score() -> None:
    score = estimate_mos(latency_ms=190, jitter_ms=40, packet_loss=3.0)
    assert score.mos < 4.1
    assert score.status in {Status.WARNING, Status.BREACH}
