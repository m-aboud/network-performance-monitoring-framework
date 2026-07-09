from __future__ import annotations

from dataclasses import dataclass

from netperfmon.models import SloResult, Status


@dataclass(frozen=True)
class SloObjective:
    name: str
    target: float
    higher_is_better: bool = True

    def evaluate(self, current: float) -> SloResult:
        if self.higher_is_better:
            status = Status.OK if current >= self.target else Status.BREACH
            budget = max(0.0, (current - self.target) / max(100 - self.target, 0.0001))
        else:
            status = Status.OK if current <= self.target else Status.BREACH
            budget = max(0.0, (self.target - current) / max(self.target, 0.0001))

        if status == Status.BREACH:
            warning_margin = 0.0
        elif self.higher_is_better:
            warning_margin = current - self.target
        else:
            warning_margin = self.target - current

        if status == Status.OK and warning_margin < abs(self.target) * 0.02:
            status = Status.WARNING

        return SloResult(
            name=self.name,
            target=self.target,
            current=round(current, 4),
            status=status,
            error_budget_remaining=round(budget, 4),
            details=self._details(current, status),
        )

    def _details(self, current: float, status: Status) -> str:
        comparator = ">=" if self.higher_is_better else "<="
        return f"{self.name}: current {current:.4f}, target {comparator} {self.target:.4f}, status={status.value}"


def availability_from_bad_minutes(total_minutes: int, bad_minutes: int) -> float:
    if total_minutes <= 0:
        raise ValueError("total_minutes must be positive")
    good = max(total_minutes - bad_minutes, 0)
    return round((good / total_minutes) * 100, 4)


def burn_rate(target_percentage: float, current_percentage: float) -> float:
    """Return consumed-error-budget multiple.

    Example: target 99.9 allows 0.1% error. Current 99.7 has 0.3% error,
    meaning the service is burning budget at 3x the allowed rate.
    """
    allowed_error = max(100 - target_percentage, 0.0001)
    observed_error = max(100 - current_percentage, 0)
    return round(observed_error / allowed_error, 2)
