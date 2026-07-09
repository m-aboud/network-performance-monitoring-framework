from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ElasticFirewallQuery:
    index: str = "firewall-*"

    def violation_spike_query(self, minutes: int = 15) -> dict[str, Any]:
        return {
            "query": {
                "bool": {
                    "filter": [
                        {"range": {"@timestamp": {"gte": f"now-{minutes}m"}}},
                        {"term": {"network.policy_compliant": False}},
                    ]
                }
            },
            "aggs": {
                "by_rule": {"terms": {"field": "rule.name.keyword", "size": 10}},
                "by_src": {"terms": {"field": "source.ip", "size": 10}},
                "by_dst": {"terms": {"field": "destination.ip", "size": 10}},
            },
            "size": 0,
        }

    def risky_allow_query(self, hours: int = 24) -> dict[str, Any]:
        return {
            "query": {
                "bool": {
                    "filter": [
                        {"range": {"@timestamp": {"gte": f"now-{hours}h"}}},
                        {"term": {"event.action": "allow"}},
                        {"terms": {"destination.port": [22, 3389, 445, 1433, 3306]}},
                    ],
                    "must_not": [
                        {"terms": {"source.zone.keyword": ["admin", "jump-host", "trusted-mgmt"]}}
                    ],
                }
            },
            "aggs": {
                "ports": {"terms": {"field": "destination.port", "size": 10}},
                "source_zones": {"terms": {"field": "source.zone.keyword", "size": 10}},
            },
            "size": 50,
        }
