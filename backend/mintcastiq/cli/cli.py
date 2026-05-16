import click
import os
import django
from pathlib import Path

from mintcastiq.cli.dispatcher import dispatch_parse
from mintcastiq.cli.json_builder import build_json_from_flat_cards


@click.group()
def mintcastiq_cli():
    from .django_init import init_django
    init_django()


@mintcastiq_cli.command("parse")
@click.option("-i", "--input", "input_path", required=True, type=click.Path(exists=True))
@click.option("-o", "--output", "output_path", required=False, type=click.Path())
@click.option("-c", "--company", required=True,
              type=click.Choice(["beckett", "ludex", "topps", "psa", "pricecharting"]))
@click.option("--sport", required=True)
@click.option("--set-year", required=True, type=int)
@click.option("--publisher", required=True)
@click.option("--set-name", required=True)
@click.option("--dry-run", is_flag=True, default=False)
@click.option("--debug", is_flag=True, default=False)
def parse_cmd(input_path, output_path, company, sport, set_year, publisher, set_name, dry_run, debug):

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mintcastiq.settings")
    django.setup()

    from mintcastiq.models.dim_set import DimSet

    dim_set_rows = list(
        DimSet.objects.filter(
            sport=sport,
            set_year=set_year,
            publisher=publisher,
            set_name=set_name,
        )
    )

    if not dim_set_rows:
        raise click.ClickException("No dim_set rows found for this set.")

    cards = dispatch_parse(
        input_path=Path(input_path),
        vendor=company,
        dim_set_rows=dim_set_rows,
    )

    if dry_run:
        for c in cards[:20]:
            click.echo(c)
        return

    if not output_path:
        raise click.UsageError("Output file required unless using --dry-run")

    json_text = build_json_from_flat_cards(
        cards,
        set_year,
        publisher,
        set_name,
        sport,
        dim_set_rows,
    )

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(json_text)

    click.echo(f"Output written to {output_path}")


@mintcastiq_cli.command("ingest-json")
@click.argument("json_path", type=click.Path(exists=True))
@click.option("--dry-run", is_flag=True, default=False)
def ingest_json_cmd(json_path, dry_run):
    from mintcastiq.cli.ingest_json import ingest_json_to_staging, ingest_json_dry_run

    if dry_run:
        ingest_json_dry_run(json_path)
        return

    count = ingest_json_to_staging(json_path)
    click.echo(f"Ingested {count} rows into stg_card.")
