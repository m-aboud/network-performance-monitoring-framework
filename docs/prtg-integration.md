# PRTG Integration

## Purpose

Many enterprises already rely on PRTG for network monitoring. This framework does not replace PRTG;
it adds an SLO and correlation layer on top of existing sensors.

## Integration pattern

1. Use PRTG HTTP API to read sensor inventory and status.
2. Normalize sensor state into framework events.
3. Convert device-level symptoms into service-level metrics.
4. Expose metrics through the `netperfmon` Prometheus exporter.
5. Visualize and alert through Grafana/Prometheus.

## Recommended sensor mapping

| PRTG sensor type | Framework metric |
|---|---|
| Ping | latency, availability |
| SNMP Traffic | bandwidth, drops, loss symptoms |
| QoS Round Trip | jitter, packet loss, MOS |
| SNMP CPU/Memory | device health context |
| Syslog Receiver | firewall/routing event context |

## Security notes

- Do not commit PRTG credentials to Git.
- Use read-only API credentials.
- Restrict API access to the monitoring subnet.
- Rotate passhash/API token regularly.
