import sys
import os
import json
import logging
import click
import django

# ----------------------------------------------------------------------
# Ensure backend is on sys.path BEFORE any Django imports
# ----------------------------------------------------------------------
BACKEND_ROOT = "/opt/mintcastiq_web/backend"
if BACKEND_ROOT not in sys.path:
    sys.path.insert(0, BACKEND_ROOT)

# ----------------------------------------------------------------------
# Import vendor parser (safe: does NOT import Django)
# ----------------------------------------------------------------------
from mintcastiq_cli.parser_beckett_txt import parse_beckett_file

logger = logging.getLogger(__name__)
print("Init LOGGER...")


# ======================================================================
# CLICK ROOT
# ======================================================================
@click.group()
def cli():
    """MintCastIQ Checklist Parser CLI"""
    pass


# ======================================================================
# PARSE COMMAND
# ======================================================================
@cli.command()
@click.option("-i", "--input", "input_path", required=True, help="Input TXT file")
@click.option("-o", "--output", "output_path", required=True, help="Output JSON file")
@click.option("-c", "--company", "company", required=True,
              type=click.Choice(["beckett"]), help="Vendor format")
@click.option("--sport", required=True)
@click.option("--set-year", required=True, type=int)
@click.option("--publisher", required=True)
@click.option("--set-name", required=True)
@click.option("--dry-run", is_flag=True, default=False)
@click.option("--debug", is_flag=True, default=False)
def parse(input_path, output_path, company, sport, set_year, publisher, set_name, dry_run, debug):
    """
    Parse a vendor checklist file into MintCastIQ JSON format.
    """

    # ------------------------------------------------------------------
    # 1. Django Initialization
    # ------------------------------------------------------------------
    if debug:
        print("DEBUG: Setting up Django...")

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mintcastiq.settings")
    django.setup()

    # Import Django modules *after* setup
    from mintcastiq.models.dim_set import DimSet

    if debug:
        print("DEBUG: Django initialized.")
        print("DEBUG: Importing DimSet...")

    # ------------------------------------------------------------------
    # 2. Load dim_set rows
    # ------------------------------------------------------------------
    dim_set_rows = list(
        DimSet.objects.filter(
            sport=sport,
            set_year=set_year,
            publisher=publisher,
            set_name=set_name
        )
    )

    print(f"DIM SET ROWS: {len(dim_set_rows)}")
    for r in dim_set_rows:
        print("RAW:", r.raw_name)

    if not dim_set_rows:
        logger.error("No dim_set rows found for this set. Cannot continue.")
        sys.exit(1)

    # ------------------------------------------------------------------
    # 3. Read input file
    # ------------------------------------------------------------------
    with open(input_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # ------------------------------------------------------------------
    # 4. Dispatch to vendor parser
    # ------------------------------------------------------------------
    if company == "beckett":
        cards = parse_beckett_file(lines, dim_set_rows)
    else:
        logger.error(f"Unsupported vendor: {company}")
        sys.exit(1)

    print(f"Parsed {len(cards)} cards.")

    # ------------------------------------------------------------------
    # 5. Dry run
    # ------------------------------------------------------------------
    if dry_run:
        print("Dry run mode enabled. Showing first 20 cards:")
        for c in cards[:20]:
            print(c)
        return

    # ------------------------------------------------------------------
    # 6. Write output JSON
    # ------------------------------------------------------------------
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(cards, f, indent=2)

    print(f"Output written to {output_path}")


# ======================================================================
# ENTRYPOINT
# ======================================================================
if __name__ == "__main__":
    cli()
