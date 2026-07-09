from __future__ import annotations

from dataclasses import dataclass
from ipaddress import ip_address, ip_network
from typing import Any

from netperfmon.models import Status


@dataclass(frozen=True)
class FirewallDecision:
    log_id: str
    expected_action: str
    observed_action: str
    compliant: bool
    reason: str


@dataclass(frozen=True)
class FirewallComplianceReport:
    total_logs: int
    violations: int
    compliance_percentage: float
    status: Status
    decisions: list[FirewallDecision]


def _network_contains(network: str, ip: str) -> bool:
    return ip_address(ip) in ip_network(network, strict=False)


def _port_matches(rule_port: str | int, port: int) -> bool:
    if str(rule_port).lower() == "any":
        return True
    if "-" in str(rule_port):
        start, end = [int(x) for x in str(rule_port).split("-", 1)]
        return start <= port <= end
    return int(rule_port) == port


def expected_action_for_log(log: dict[str, Any], policy: dict[str, Any]) -> tuple[str, str]:
    for rule in policy.get("rules", []):
        src_match = rule.get("src", "0.0.0.0/0") == "any" or _network_contains(rule["src"], log["src_ip"])
        dst_match = rule.get("dst", "0.0.0.0/0") == "any" or _network_contains(rule["dst"], log["dst_ip"])
        port_match = _port_matches(rule.get("port", "any"), int(log["dst_port"]))
        protocol_match = rule.get("protocol", "any").lower() in {"any", log["protocol"].lower()}
        if src_match and dst_match and port_match and protocol_match:
            return rule["action"].lower(), rule.get("name", "unnamed-rule")
    return policy.get("default_action", "deny").lower(), "default-policy"


def evaluate_firewall_compliance(
    logs: list[dict[str, Any]],
    policy: dict[str, Any],
    target_percentage: float = 99.5,
) -> FirewallComplianceReport:
    decisions: list[FirewallDecision] = []
    for idx, log in enumerate(logs):
        expected, rule_name = expected_action_for_log(log, policy)
        observed = str(log["action"]).lower()
        compliant = expected == observed
        decisions.append(
            FirewallDecision(
                log_id=str(log.get("id", idx)),
                expected_action=expected,
                observed_action=observed,
                compliant=compliant,
                reason="matched " + rule_name if compliant else f"expected {expected} by {rule_name}",
            )
        )

    total = len(decisions)
    violations = sum(1 for decision in decisions if not decision.compliant)
    compliance = 100.0 if total == 0 else round(((total - violations) / total) * 100, 2)
    if compliance >= target_percentage:
        status = Status.OK
    elif compliance >= target_percentage - 1:
        status = Status.WARNING
    else:
        status = Status.BREACH

    return FirewallComplianceReport(total, violations, compliance, status, decisions)
