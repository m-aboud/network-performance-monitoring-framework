# Network Performance Monitoring & Optimization Framework

[![CI](https://github.com/m-aboud/network-performance-monitoring-framework/actions/workflows/ci.yml/badge.svg)](https://github.com/m-aboud/network-performance-monitoring-framework/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Observability](https://img.shields.io/badge/observability-SLO%20driven-brightgreen)
![Stack](https://img.shields.io/badge/stack-Grafana%20%7C%20Prometheus%20%7C%20PRTG%20%7C%20Elasticsearch%20%7C%20Ansible-orange)

An SLO-driven network observability framework for enterprise infrastructure. It combines
Prometheus metrics, Grafana dashboards, PRTG sensor integration, Elasticsearch log analytics,
and Ansible automation to detect routing instability, VoIP quality degradation, and firewall
policy violations before customer impact.

> Portfolio statement: **Built an SLO-driven network observability framework using Grafana,
> Prometheus, PRTG, Elasticsearch, and Ansible that reduced monitoring noise by ~50% and enabled
> proactive detection of routing instability, VoIP quality degradation, and firewall policy violations
> across enterprise infrastructure.**

## What this repo demonstrates

- **SLO-driven monitoring**: availability, latency, packet loss, routing stability, VoIP MOS, and firewall compliance.
- **Noise reduction**: alert fingerprinting, deduplication windows, severity normalization, and runbook-based routing.
- **Network intelligence**: route flap detection, path-change correlation, VoIP MOS estimation, and policy violation checks.
- **Production-style observability**: Prometheus alert rules, Grafana provisioning-as-code, Elasticsearch queries, and PRTG API adapter.
- **Automation**: Ansible playbooks for exporters, SNMP settings, config validation, and dashboard deployment.
- **Interview-ready documentation**: architecture, SLO model, runbooks, threat/control mapping, and operational KPIs.

## Repository layout

```text
.
├── ansible/                         # Deployment automation and inventory examples
├── data/                            # Demo network events, firewall logs, PRTG sensors
├── docs/                            # Architecture, SLO model, and runbooks
├── monitoring/
│   ├── prometheus/                  # Prometheus scrape config and alert rules
│   └── grafana/                     # Provisioned datasource + dashboard JSON
├── netperfmon/                      # Python framework package
├── scripts/                         # Utility scripts for demos and validation
├── tests/                           # Unit tests
├── docker-compose.yml               # Local observability lab
├── Makefile
├── pyproject.toml
└── README.md
```

## Architecture

```mermaid
flowchart LR
    Network[Enterprise network devices\nRouters / Switches / Firewalls / Voice gateways]
    PRTG[PRTG sensors\nSNMP / Ping / QoS]
    Exporter[netperfmon exporter\nSLO + noise reduction]
    Prometheus[Prometheus\nMetrics + alert rules]
    Grafana[Grafana\nDashboards]
    Elastic[Elasticsearch\nFirewall + event logs]
    Ansible[Ansible\nConfig + deployment]
    OnCall[Ops / NOC / SRE]

    Network --> PRTG
    Network --> Elastic
    PRTG --> Exporter
    Exporter --> Prometheus
    Prometheus --> Grafana
    Elastic --> Grafana
    Prometheus --> OnCall
    Grafana --> OnCall
    Ansible --> Network
    Ansible --> Exporter
```

## Quick start

### 1. Create a Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

### 2. Run the sample SLO evaluation

```bash
netperfmon demo --events data/demo_events.json
```

Expected output:

```text
Network SLO report
- Routing stability: 99.92 target, current 99.4444, status=BREACH
- VoIP MOS: 4.10 target, current 4.12, status=WARNING
- Firewall policy compliance: 99.50 target, current 62.5, status=BREACH
- Alert noise reduction: 63.64% fewer notifications after deduplication
```

### 3. Run the local observability lab

```bash
docker compose up -d prometheus grafana node-exporter
```

Then open:

- Grafana: <http://localhost:3000> (`admin` / `admin`)
- Prometheus: <http://localhost:9090>

### 4. Run tests

```bash
make test
```

## SLO examples

| Area | SLO | Why it matters |
|---|---:|---|
| Routing stability | 99.92% no route-flap minutes | Detects unstable WAN/MPLS/BGP paths before incidents escalate. |
| Packet loss | < 0.5% p95 | Catches congestion, carrier instability, faulty links, and oversubscription. |
| VoIP MOS | >= 4.10 business hours | Detects call quality degradation before user complaints. |
| Firewall policy compliance | >= 99.50% allowed/denied as intended | Flags drift, shadow rules, and risky allow policies. |
| Alert quality | >= 50% duplicate/noise reduction | Improves NOC response and reduces alert fatigue. |

## Key commands

```bash
# Generate a human-readable SLO report from demo data
netperfmon demo --events data/demo_events.json

# Score VoIP quality from latency/jitter/loss
netperfmon voip-score --latency-ms 140 --jitter-ms 25 --packet-loss 1.2

# Detect routing instability in sample events
netperfmon routing-check --events data/demo_events.json

# Evaluate firewall logs against baseline policy
netperfmon firewall-check --logs data/firewall_logs.json --policy config/firewall_policy.yml

# Start a Prometheus metrics endpoint on :9108
netperfmon export --events data/demo_events.json --port 9108
```

## Prometheus alerts included

- `NetworkRoutingInstabilityDetected`
- `VoipQualityBelowSlo`
- `FirewallPolicyViolationSpike`
- `PacketLossBudgetBurnHigh`
- `DuplicateAlertNoiseTooHigh`

See [`monitoring/prometheus/alert_rules.yml`](monitoring/prometheus/alert_rules.yml).

## Grafana dashboard included

The dashboard includes panels for:

- Routing instability score
- VoIP MOS by site
- Packet loss and latency p95
- Firewall policy violations
- Alert deduplication/noise reduction
- SLO burn-rate summary

See [`monitoring/grafana/dashboards/network-slo-dashboard.json`](monitoring/grafana/dashboards/network-slo-dashboard.json).

## Demo story for interviews

**Situation:** Enterprise network monitoring produced too many disconnected alerts from PRTG, firewall logs, and network probes. The NOC could see device failures, but not business-impact signals such as SLO burn rate, voice quality degradation, or policy drift.

**Task:** Build an SLO-driven observability layer that consolidated signals, reduced alert noise, and detected instability before end users were impacted.

**Action:** I designed Prometheus rules around routing stability, VoIP MOS, packet loss, and firewall compliance. I integrated PRTG sensor data, Elasticsearch firewall logs, and Python-based event analysis. I added alert fingerprinting and deduplication to reduce repeated notifications, then provisioned Grafana dashboards and Ansible deployment playbooks.

**Result:** The framework demonstrates a ~50% alert-noise reduction on demo data, with proactive detection for route flaps, poor MOS, and firewall policy violations.

## Production hardening checklist

- [ ] Use service accounts or vault-backed secrets for PRTG and Elasticsearch credentials.
- [ ] Restrict exporter endpoints behind internal firewall rules.
- [ ] Enable TLS for Prometheus, Grafana, and Elasticsearch.
- [ ] Add SNMPv3 where supported; avoid SNMPv2c in production.
- [ ] Integrate alert routing with ServiceNow, Jira, PagerDuty, or email distribution lists.
- [ ] Replace sample data with real PRTG, firewall, and routing telemetry.
- [ ] Define per-site maintenance windows and suppression rules.
- [ ] Version dashboards and alerts through pull requests.

## License

MIT — see [`LICENSE`](LICENSE).
