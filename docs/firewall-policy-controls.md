# Firewall Policy Controls

## Alert

`FirewallPolicyViolationSpike`

## Control objective

Firewall actions should match the approved baseline policy. Unexpected allows are higher risk
than unexpected denies and should be prioritized.

## Detection logic

The framework evaluates each firewall log against a simple policy baseline:

1. Match source network.
2. Match destination network.
3. Match destination port.
4. Match protocol.
5. Compare observed action with expected action.

## Examples of violations

- Direct SSH/RDP access to server networks from untrusted subnets.
- SMB traffic from user VLANs to database or server networks.
- Database access from non-application tiers.
- Any allow action where baseline expects deny.

## First checks

1. Identify source IP, destination IP, destination port, and observed firewall action.
2. Check whether a temporary change ticket approved the traffic.
3. Review matching firewall rule and rule order.
4. Check for shadowed or overly broad rules.
5. Confirm whether NAT changed the apparent source or destination.

## Remediation examples

- Disable or narrow overly broad allow rules.
- Move management access behind jump hosts.
- Add explicit deny rules for risky east-west traffic.
- Update policy baseline after approved architecture changes.
- Create a post-change validation query in Elasticsearch.
