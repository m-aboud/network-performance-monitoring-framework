# Runbook: VoIP Quality Degradation

## Alert

`VoipQualityBelowSlo`

## Impact

Low MOS typically appears to users as robotic audio, delay, one-way audio, dropped calls,
or intermittent voice clipping.

## First checks

1. Check latency, jitter, and packet loss for the affected site.
2. Confirm whether degradation is during business hours or a known maintenance window.
3. Validate QoS markings at access switch, WAN edge, and provider handoff.
4. Review WAN queue drops and shaping/policing configuration.
5. Check voice gateway CPU, memory, interface errors, and SIP trunk status.
6. Correlate with route changes and carrier incidents.

## Escalation

Escalate to voice/network teams if:

- MOS remains below 4.10 for 10 minutes.
- Packet loss is above 1% during calls.
- Jitter is above 30 ms for multiple sites.
- Users report call quality issues from the same branch or subnet.

## Remediation examples

- Restore QoS trust boundary and DSCP preservation.
- Move voice traffic away from unstable WAN path.
- Fix duplex/interface errors.
- Increase WAN capacity or tune shaping queues.
- Engage SIP/provider support with packet captures and timestamps.
