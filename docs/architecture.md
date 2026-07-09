# Architecture

## Goal

The framework converts low-level network telemetry into SLO-oriented operational signals:

- Is the network stable enough for the business service?
- Is voice quality degrading before users complain?
- Are firewall policies behaving as intended?
- Are we reducing alert fatigue instead of adding new noise?

## Data sources

| Source | Example signals | Framework use |
|---|---|---|
| PRTG | Ping, SNMP traffic, QoS, device status | Existing sensor inventory and first-level health telemetry. |
| Prometheus | Exported SLO metrics, synthetic probes, node/network exporters | Alerting, time-series SLO calculations, dashboard panels. |
| Elasticsearch | Firewall logs, syslog, policy decision logs | Search, aggregation, policy violation detection. |
| Ansible | Device inventory, exporter deployment, config validation | Repeatable deployment and baseline checks. |

## Main components

1. **Collectors** normalize telemetry from PRTG, events, and log sources.
2. **Analyzers** calculate route flap status, VoIP MOS, firewall compliance, and alert-noise reduction.
3. **Exporter** exposes SLO metrics to Prometheus.
4. **Alert rules** use service-level symptoms, not raw device symptoms only.
5. **Grafana dashboards** show executive and NOC views of the same SLO model.
6. **Runbooks** connect every alert to practical triage steps.

## Design principles

- Business SLOs first, raw device metrics second.
- Alert only when action is required.
- Deduplicate repeated symptoms within a time window.
- Keep dashboards and alert rules version-controlled.
- Prefer proactive indicators: route flaps, MOS trend, packet loss budget burn, and policy drift.
