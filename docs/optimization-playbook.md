# Network Optimization Playbook

## 1. Reduce monitoring noise

- Group alerts by service, site, device, peer, interface, and SLO.
- Suppress identical fingerprints for 15 minutes.
- Avoid paging on raw device symptoms unless there is service impact.
- Attach runbook URLs to all alerts.

## 2. Improve routing stability

- Track route flaps per peer and prefix.
- Correlate route changes with packet loss and MOS degradation.
- Use maintenance windows to avoid false positives during planned work.
- Keep route-policy changes behind peer review.

## 3. Improve VoIP quality

- Preserve DSCP markings end to end.
- Monitor jitter and loss, not latency alone.
- Correlate call quality with WAN interface drops and queue utilization.
- Keep separate SLOs for HQ, branch, and remote users.

## 4. Improve firewall hygiene

- Compare observed action with baseline expected action.
- Flag broad allow rules and direct management access.
- Review top sources/destinations during policy violation spikes.
- Validate every firewall change with post-change queries.

## 5. Measure success

| KPI | Target |
|---|---:|
| Duplicate alert reduction | >= 50% |
| Critical alerts with runbook | 100% |
| Routing instability MTTD | < 5 minutes |
| VoIP quality MTTD | < 10 minutes |
| Firewall drift MTTD | < 15 minutes |
