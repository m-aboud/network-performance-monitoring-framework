from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from netperfmon.exporter import serve
from netperfmon.firewall import evaluate_firewall_compliance
from netperfmon.io import alerts_from_events, load_events, load_json, load_yaml
from netperfmon.noise import deduplicate_alerts
from netperfmon.routing import detect_route_flaps
from netperfmon.slo import SloObjective, availability_from_bad_minutes, burn_rate
from netperfmon.voip import estimate_mos

app = typer.Typer(help="Network SLO monitoring and optimization toolkit")
console = Console()


@app.command()
def demo(events: Path = typer.Option(Path("data/demo_events.json"), help="Path to demo events JSON")) -> None:
    """Run a complete sample network SLO report."""
    all_events = load_events(events)
    routing_findings = detect_route_flaps(all_events)
    alerts = alerts_from_events(all_events)
    _, noise_report = deduplicate_alerts(alerts)

    routing_bad_minutes = sum(f.flaps * 2 for f in routing_findings)
    routing_current = availability_from_bad_minutes(24 * 60, routing_bad_minutes)
    routing_slo = SloObjective("Routing stability", 99.92).evaluate(routing_current)

    voip_event = next(e for e in all_events if e.event_type == "voip_degradation")
    voip = estimate_mos(
        latency_ms=float(voip_event.labels["latency_ms"]),
        jitter_ms=float(voip_event.labels["jitter_ms"]),
        packet_loss=float(voip_event.labels["packet_loss"]),
    )
    voip_slo = SloObjective("VoIP MOS", 4.10).evaluate(voip.mos)

    firewall_logs = load_json("data/firewall_logs.json")
    firewall_policy = load_yaml("config/firewall_policy.yml")
    fw = evaluate_firewall_compliance(firewall_logs, firewall_policy)
    fw_slo = SloObjective("Firewall policy compliance", 99.50).evaluate(fw.compliance_percentage)

    console.print("[bold]Network SLO report[/bold]")
    for result in [routing_slo, voip_slo, fw_slo]:
        console.print(
            f"- {result.name}: {result.target} target, current {result.current}, "
            f"status={result.status.value}, burn_rate={burn_rate(result.target, result.current)}x"
        )
    console.print(f"- Alert noise reduction: {noise_report.reduction_percentage}% fewer notifications after deduplication")


@app.command("voip-score")
def voip_score(
    latency_ms: float,
    jitter_ms: float,
    packet_loss: float = typer.Option(..., help="Packet loss percentage, e.g. 1.2"),
) -> None:
    score = estimate_mos(latency_ms, jitter_ms, packet_loss)
    console.print_json(data=score.__dict__ | {"status": score.status.value})


@app.command("routing-check")
def routing_check(events: Path = typer.Option(Path("data/demo_events.json"))) -> None:
    findings = detect_route_flaps(load_events(events))
    table = Table(title="Routing instability findings")
    for column in ["Site", "Device", "Peer", "Flaps", "Window", "Status"]:
        table.add_column(column)
    for item in findings:
        table.add_row(item.site, item.device, item.peer, str(item.flaps), f"{item.window_minutes}m", item.status.value)
    console.print(table)


@app.command("firewall-check")
def firewall_check(
    logs: Path = typer.Option(Path("data/firewall_logs.json")),
    policy: Path = typer.Option(Path("config/firewall_policy.yml")),
) -> None:
    report = evaluate_firewall_compliance(load_json(logs), load_yaml(policy))
    console.print_json(
        data={
            "total_logs": report.total_logs,
            "violations": report.violations,
            "compliance_percentage": report.compliance_percentage,
            "status": report.status.value,
            "violations_sample": [d.__dict__ for d in report.decisions if not d.compliant][:10],
        }
    )


@app.command()
def export(
    events: Path = typer.Option(Path("data/demo_events.json")),
    port: int = typer.Option(9108),
    interval_seconds: int = typer.Option(30),
) -> None:
    """Expose sample network SLO metrics for Prometheus scraping."""
    console.print(f"Serving network SLO metrics on :{port}/metrics")
    serve(events, port, interval_seconds)


if __name__ == "__main__":
    app()
