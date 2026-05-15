"""
MintCastIQ CLI (Click-based)

This module provides the Click command group and the `parse` command.
It is designed to run *inside* the Django project without sys.path hacks
and without referencing the old standalone mintcastiq_cli package.

All Django initialization is done lazily inside the command function.
"""

import json
import logging
import os
import sys
import click
import django

from pathlib import Path

# Local imports (inside unified project)
from mintcastiq.cli.dispatcher import dispatch_parse
from mintcastiq.cli.json_builder import build_json_from_flat_cards

logger = logging.getLogger(__name__)


# ------------------------------------------------------------
# Main CLI group
# ------------------------------------------------------------
@click.group()
def mintcastiq_cli():
    """MintCastIQ CLI"""
    pass


# ------------------------------------------------------------
# PARSE COMMAND
# ------------------------------------------------------------
@mintcastiq_cli.command("parse", help="Parse a vendor checklist file into MintCastIQ JSON format.")
@click.option(
    "-i", "--input", "input_path",
    required=True,
    type=click.Path(exists=True),
    help="Input checklist file (TXT, CSV, XLSX, etc.)."
)
@click.option(
    "-o", "--output", "output_path",
    required=False,
    type=click.Path(),
    help="Output JSON file (required unless using --dry-run)."
)
@click.option(
    "-c", "--company", "company",
    required=True,
    type=click.Choice(["beckett", "ludex", "topps", "psa", "pricecharting"]),
    help="Vendor format to use for parsing."
)
@click.option("--sport", required=True)
@click.option("--set-year", required=True, type=int)
@click.option("--publisher", required=True)
@click.option("--set-name", required=True)
@click.option("--dry-run", is_flag=True, default=False)
@click.option("--debug", is_flag=True, default=False)
@click.pass_context
def parse_cmd(ctx, input_path, output_path, company, sport, set_year, publisher, set_name, dry_run, debug):
    """Parse vendor checklist into MintCastIQ JSON."""
    # your parse logic here
    pass


# ------------------------------------------------------------
# INGEST JSON COMMAND
# ------------------------------------------------------------
@mintcastiq_cli.command("ingest-json", help="Stage JSON into database")
@click.argument("json_path", type=click.Path(exists=True))
@click.option("--dry-run", is_flag=True, default=False, help="Show rows that would be inserted.")
@click.pass_context
def ingest_json_cmd(ctx, json_path, dry_run):
    from mintcastiq.cli.ingest_json import ingest_json_to_staging, ingest_json_dry_run

    if dry_run:
        ingest_json_dry_run(json_path)
        return

    count = ingest_json_to_staging(json_path)
    click.echo(f"Ingested {count} rows into stg_card.")


    # ------------------------------------------------------------------
    # 1. Django Initialization
    # ------------------------------------------------------------------
    if debug:
        print("DEBUG: Initializing Django...")

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mintcastiq.settings")
    django.setup()

    from mintcastiq.models.dim_set import DimSet

    if debug:
        print("DEBUG: Django initialized.")
        print("DEBUG: Querying DimSet...")

    # ------------------------------------------------------------------
    # 2. Load dim_set rows
    # ------------------------------------------------------------------
    print(f"Sport={sport}, Year={set_year}, Publisher={publisher}, Set={set_name}")
    dim_set_rows = list(
        DimSet.objects.filter(
            sport=sport,
            set_year=set_year,
            publisher=publisher,
            set_name=set_name,
        )
    )

    print(f"DIM SET ROWS: {len(dim_set_rows)}")
    for r in dim_set_rows:
        print("RAW:", r.raw_name)

    if not dim_set_rows:
        logger.error("No dim_set rows found for this set. Cannot continue.")
        sys.exit(1)

    dim_set_lookup = { row.id: row.raw_name for row in dim_set_rows }

    # ------------------------------------------------------------------
    # 3. Dispatch to vendor parser
    # ------------------------------------------------------------------
    try:
        cards = dispatch_parse(
            input_path=Path(input_path),
            vendor=company,
            dim_set_rows=dim_set_rows,
        )
    except Exception as exc:
        logger.error(f"Parser failed: {exc}")
        sys.exit(1)
    num_cards = len(cards)
    print(f"Read {num_cards} cards.")

    # ------------------------------------------------------------------
    # 4. Dry run mode
    # ------------------------------------------------------------------
    if dry_run:
        print("Dry run mode enabled. Showing first 20 cards:")
        for c in cards[:20]:
            print(c)
        return

    # ------------------------------------------------------------------
    # 5. Normal output mode
    # ------------------------------------------------------------------
    if not output_path:
        raise click.UsageError(
            "Output file required unless using --dry-run"
        )

    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(
                build_json_from_flat_cards(
                    cards,
                    set_year,
                    publisher,
                    set_name,
                    sport,
                    dim_set_lookup
                )
            )
            # json.dump(cards, f, indent=2)

        print(f"Output written to {output_path}")
    except Exception as exc:
        logger.error(f"Failed to write output: {exc}")
        sys.exit(1)

def ingest_json_command(json_path):
    from mintcastiq.cli.ingest_json import ingest_json_to_staging

    count = ingest_json_to_staging(json_path)
    click.echo(f"Ingested {count} rows into stg_card.")

# ======================================================================
# ENTRYPOINT
# ======================================================================
if __name__ == "__main__":
    mintcastiq_cli()
