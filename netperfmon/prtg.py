from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests


@dataclass(frozen=True)
class PrtgSensor:
    objid: int
    device: str
    sensor: str
    status: str
    lastvalue: str
    priority: str | None = None


class PrtgClient:
    """Minimal PRTG HTTP API adapter.

    The adapter intentionally keeps authentication outside source control. Use an
    environment-backed API token/passhash in production.
    """

    def __init__(self, base_url: str, username: str, token: str, timeout: int = 10) -> None:
        self.base_url = base_url.rstrip("/")
        self.username = username
        self.token = token
        self.timeout = timeout

    def _get(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        auth_params = {"username": self.username, "passhash": self.token}
        response = requests.get(
            f"{self.base_url}/{path.lstrip('/')}",
            params={**params, **auth_params},
            timeout=self.timeout,
        )
        response.raise_for_status()
        return response.json()

    def sensors(self, columns: str = "objid,device,sensor,status,lastvalue,priority") -> list[PrtgSensor]:
        payload = self._get("api/table.json", {"content": "sensors", "columns": columns})
        return [
            PrtgSensor(
                objid=int(item["objid"]),
                device=str(item.get("device", "unknown")),
                sensor=str(item.get("sensor", "unknown")),
                status=str(item.get("status", "unknown")),
                lastvalue=str(item.get("lastvalue", "")),
                priority=str(item.get("priority")) if item.get("priority") is not None else None,
            )
            for item in payload.get("sensors", [])
        ]
