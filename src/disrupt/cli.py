"""CLI interface for Cockroach Cloud Disruption API."""

import json
import os
import sys
from pathlib import Path

import click
from dotenv import load_dotenv
from rich.console import Console
from rich.table import Table

from .api import DisruptionAPIError, DisruptionClient

# Load .env file from current directory if it exists
load_dotenv()

console = Console()


@click.group()
@click.option(
    "--api-key",
    envvar="CC_API_KEY",
    help="Cockroach Cloud API key (or set CC_API_KEY env var)",
)
@click.pass_context
def cli(ctx: click.Context, api_key: str | None):
    """CLI tool for Cockroach Cloud Disruption API.

    Simulate cluster failures for chaos testing on CockroachDB Cloud Advanced clusters.
    """
    ctx.ensure_object(dict)
    try:
        ctx.obj["client"] = DisruptionClient(api_key)
        ctx.obj["default_cluster_id"] = os.getenv("CLUSTER_ID")
    except DisruptionAPIError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)


@cli.command()
@click.argument("cluster_id", required=False)
@click.pass_context
def nodes(ctx: click.Context, cluster_id: str | None):
    """List all nodes in a cluster.

    CLUSTER_ID: The cluster support ID from CockroachDB Cloud (optional if CLUSTER_ID env var is set)
    """
    client: DisruptionClient = ctx.obj["client"]
    cluster_id = cluster_id or ctx.obj["default_cluster_id"]

    if not cluster_id:
        console.print("[red]Error:[/red] CLUSTER_ID required. Provide as argument or set CLUSTER_ID env var.")
        sys.exit(1)

    try:
        result = client.list_nodes(cluster_id)

        table = Table(title=f"Nodes in Cluster {cluster_id}")
        table.add_column("Name", style="cyan")
        table.add_column("Region", style="yellow")
        table.add_column("Status")

        for node in result.get("nodes", []):
            status = node.get("status", "")
            status_style = "green" if status == "LIVE" else "red"
            table.add_row(
                node.get("name", ""),
                node.get("region_name", ""),
                f"[{status_style}]{status}[/{status_style}]",
            )

        console.print(table)

    except DisruptionAPIError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)


@cli.command()
@click.argument("cluster_id", required=False)
@click.option(
    "--region",
    "-r",
    required=True,
    help="Region code (e.g., us-central1, ap-south-1)",
)
@click.option(
    "--node",
    "-n",
    multiple=True,
    help="Node name(s) to disrupt (can be specified multiple times). Omit for whole region failure.",
)
@click.option(
    "--spec-file",
    "-f",
    type=click.Path(exists=True, path_type=Path),
    help="JSON file with disruption specification (overrides --region and --node)",
)
@click.pass_context
def disrupt(
    ctx: click.Context,
    cluster_id: str | None,
    region: str | None,
    node: tuple[str, ...],
    spec_file: Path | None,
):
    """Create a disruption (simulate failure).

    CLUSTER_ID: The cluster support ID from CockroachDB Cloud (optional if CLUSTER_ID env var is set)

    Examples:

    \b
    # Fail whole region
    disrupt --region us-central1

    \b
    # Fail single node
    disrupt --region us-central1 --node cockroachdb-abc123

    \b
    # Fail multiple nodes
    disrupt --region us-central1 --node cockroachdb-abc123 --node cockroachdb-def456

    \b
    # Use JSON spec file
    disrupt --spec-file disruption.json
    """
    client: DisruptionClient = ctx.obj["client"]
    cluster_id = cluster_id or ctx.obj["default_cluster_id"]

    if not cluster_id:
        console.print("[red]Error:[/red] CLUSTER_ID required. Provide as argument or set CLUSTER_ID env var.")
        sys.exit(1)

    try:
        if spec_file:
            with open(spec_file) as f:
                disruption_spec = json.load(f)
        else:
            if not region:
                console.print(
                    "[red]Error:[/red] --region is required when not using --spec-file"
                )
                sys.exit(1)

            is_whole_region = len(node) == 0
            spec_dict: dict = {
                "region_code": region,
                "is_whole_region": is_whole_region,
            }

            if not is_whole_region:
                spec_dict["pods"] = list(node)

            disruption_spec = {"regional_disruptor_specifications": [spec_dict]}

        console.print("\n[yellow]Disruption Specification:[/yellow]")
        console.print(json.dumps(disruption_spec, indent=2))
        console.print()

        if click.confirm("Execute this disruption?", default=False):
            result = client.create_disruption(cluster_id, disruption_spec)
            console.print("[green]✓[/green] Disruption created successfully")
            if result:
                console.print(json.dumps(result, indent=2))
        else:
            console.print("[yellow]Disruption cancelled[/yellow]")

    except DisruptionAPIError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        console.print(f"[red]Invalid JSON in spec file:[/red] {e}")
        sys.exit(1)
    except Exception as e:
        console.print(f"[red]Unexpected error:[/red] {e}")
        sys.exit(1)


@cli.command()
@click.argument("cluster_id", required=False)
@click.pass_context
def clear(ctx: click.Context, cluster_id: str | None):
    """Clear all disruptions (restore cluster).

    CLUSTER_ID: The cluster support ID from CockroachDB Cloud (optional if CLUSTER_ID env var is set)
    """
    client: DisruptionClient = ctx.obj["client"]
    cluster_id = cluster_id or ctx.obj["default_cluster_id"]

    if not cluster_id:
        console.print("[red]Error:[/red] CLUSTER_ID required. Provide as argument or set CLUSTER_ID env var.")
        sys.exit(1)

    try:
        if click.confirm(
            f"Clear all disruptions for cluster {cluster_id}?", default=False
        ):
            result = client.clear_disruption(cluster_id)
            console.print("[green]✓[/green] Disruptions cleared successfully")
            if result:
                console.print(json.dumps(result, indent=2))
        else:
            console.print("[yellow]Clear cancelled[/yellow]")

    except DisruptionAPIError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)


@cli.command("generate-spec")
@click.option(
    "--region",
    "-r",
    required=True,
    help="Region code (e.g., us-central1, ap-south-1)",
)
@click.option(
    "--node",
    "-n",
    multiple=True,
    help="Node name(s) to disrupt (can be specified multiple times). Omit for whole region failure.",
)
@click.option(
    "--output",
    "-o",
    type=click.Path(path_type=Path),
    help="Output file (prints to stdout if not specified)",
)
def generate_spec(region: str, node: tuple[str, ...], output: Path | None):
    """Generate a disruption specification JSON.

    Examples:

    \b
    # Whole region failure
    disrupt generate-spec --region us-central1 -o disruption.json

    \b
    # Single node failure
    disrupt generate-spec --region us-central1 --node cockroachdb-abc123 -o disruption.json

    \b
    # Multiple node failure
    disrupt generate-spec --region us-central1 --node cockroachdb-abc123 --node cockroachdb-def456
    """
    is_whole_region = len(node) == 0
    spec_dict: dict = {
        "region_code": region,
        "is_whole_region": is_whole_region,
    }

    if not is_whole_region:
        spec_dict["pods"] = list(node)

    disruption_spec = {"regional_disruptor_specifications": [spec_dict]}

    spec_json = json.dumps(disruption_spec, indent=2)

    if output:
        output.write_text(spec_json + "\n")
        console.print(f"[green]✓[/green] Specification written to {output}")
    else:
        console.print(spec_json)


if __name__ == "__main__":
    cli()
