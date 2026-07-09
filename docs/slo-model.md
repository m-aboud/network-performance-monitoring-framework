# SLO Model

## SLO catalogue

| SLO | Target | Measurement | Alert condition |
|---|---:|---|---|
| Routing stability | 99.92% | Good minutes without route flap symptoms | Route flaps exceed threshold. |
| Packet loss | p95 < 0.5% | WAN and branch packet-loss percentage | Loss burns error budget for 5 minutes. |
| VoIP MOS | >= 4.10 | Estimated MOS from latency, jitter, and loss | MOS below target for 10 minutes. |
| Firewall compliance | >= 99.50% | Expected vs observed policy action | Compliance below target. |
| Alert quality | >= 50% duplicate reduction | Original vs deduplicated alert count | Reduction below expected quality threshold. |

## Error budget example

If routing stability target is **99.92%**, the monthly error budget is **0.08%** of minutes.
For a 30-day month:

```text
30 days × 24 hours × 60 minutes = 43,200 minutes
43,200 × 0.0008 = 34.56 allowed bad minutes/month
```

A 20-minute route instability event consumes roughly **57.9%** of the monthly budget.

## Why SLO-driven monitoring reduces noise

Traditional device monitoring alerts on each individual symptom:

- Interface warning
- BGP session warning
- Packet loss warning
- Voice gateway warning
- Firewall deny spike

This framework groups related symptoms into service-level alerts:

- Routing instability
- VoIP quality degradation
- Firewall policy compliance breach
- Packet-loss budget burn

That grouping is what makes the monitoring signal more useful for NOC/SRE teams.
