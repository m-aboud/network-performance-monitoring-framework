# Runbook: Routing Instability

## Alert

`NetworkRoutingInstabilityDetected`

## Impact

Repeated route changes can cause intermittent application latency, failed calls, VPN instability,
slow branch access, and difficult-to-reproduce user complaints.

## First checks

1. Identify site, device, peer, prefix, and time window from the alert labels.
2. Check whether a planned network change or carrier maintenance is active.
3. Review BGP/OSPF/EIGRP adjacency logs around the first flap timestamp.
4. Check interface errors, CRCs, optics, queue drops, and CPU utilization.
5. Compare primary and backup path selection.
6. Validate route policy, prefix-list, and redistribution changes.

## Escalation

Escalate to network engineering if:

- Three or more flaps occur within 30 minutes.
- The same peer flaps across multiple sites.
- Packet loss or VoIP MOS degradation correlates with the routing event.
- The carrier circuit shows errors or state changes.

## Remediation examples

- Roll back a recent route policy change.
- Stabilize physical link or replace optics/cabling.
- Adjust BGP timers only after root-cause analysis.
- Open a carrier ticket with timestamps and interface counters.
- Apply temporary traffic engineering to move critical services to a stable path.
