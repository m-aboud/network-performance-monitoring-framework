from netperfmon.slo import SloObjective, availability_from_bad_minutes, burn_rate
from netperfmon.models import Status


def test_availability_from_bad_minutes() -> None:
    assert availability_from_bad_minutes(100, 1) == 99.0


def test_slo_breach() -> None:
    result = SloObjective("routing", 99.9).evaluate(99.5)
    assert result.status == Status.BREACH


def test_burn_rate() -> None:
    assert burn_rate(99.9, 99.7) == 3.0
