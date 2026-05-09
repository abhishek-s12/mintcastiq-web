# mintcastiq_cli/ingest_cards.py

import json
import click

from django_init import init_django

# Initialize Django before importing models
init_django()

from domain.models.dim_set import DimSet
from domain.models.dim_card import DimCard
from domain.models.ref_team import Team
from domain.models.ref_team_alias import TeamAlias
from django.db import transaction


# ------------------------------------------------------------
# Load reference data
# ------------------------------------------------------------
def load_team_lookup():
    lookup = {}
    aliases = (
        TeamAlias.objects
        .select_related("team")
        .values("team_id", "alias", "team__sport")
    )
    for row in aliases:
        key = (row["team__sport"], row["alias"].lower())
        lookup[key] = row["team_id"]
    return lookup


def load_set_lookup():
    lookup = {}
    sets = DimSet.objects.all().values(
        "id", "set_year", "publisher", "set_name", "subset_name"
    )
    for s in sets:
        key = (
            s["set_year"],
            s["publisher"].lower(),
            s["set_name"].lower(),
            (s["subset_name"] or "").lower(),
        )
        lookup[key] = s["id"]
    return lookup


# ------------------------------------------------------------
# Canonicalization helpers
# ------------------------------------------------------------
def canon(s):
    if not s:
        return ""
    return " ".join(s.strip().split())


def canon_player(name):
    return " ".join(w.capitalize() for w in name.strip().split())


# ------------------------------------------------------------
# Team normalization
# ------------------------------------------------------------
def normalize_team(raw_team, sport, team_lookup):
    return team_lookup.get((sport, raw_team.lower()))


# ------------------------------------------------------------
# Build card object (not saved yet)
# ------------------------------------------------------------
def build_card(dim_set_id, row, team_id):
    return DimCard(
        dim_set_id=dim_set_id,
        team_id=team_id,
        card_number=canon(row["card_number"]),
        player_name=canon_player(row["player_name"]),
        team_name=canon(row["team_name"]),  # printed truth
    )


# ------------------------------------------------------------
# JSON builder
# ------------------------------------------------------------
def card_to_json(card):
    return {
        "dim_set_id": card.dim_set_id,
        "team_id": card.team_id,
        "card_number": card.card_number,
        "player_name": card.player_name,
        "team_name": card.team_name,
        "checksum": card.checksum,
        "friendly_name": card.friendly_name,
    }


# ------------------------------------------------------------
# CLI Command
# ------------------------------------------------------------
@click.command()
@click.argument("input_json", type=click.Path(exists=True))
@click.option("--dry-run", is_flag=True, help="Do not write to DB.")
def ingest_cards(input_json, dry_run):
    """
    Ingest cards from a checklist JSON file.
    """

    with open(input_json, "r") as f:
        checklist = json.load(f)

    sport = checklist["sport"]
    set_year = checklist["set_year"]
    publisher = checklist["publisher"]
    set_name = checklist["set_name"]
    subset_name = checklist.get("subset_name", "")

    rows = checklist["cards"]

    # Load reference data
    team_lookup = load_team_lookup()
    set_lookup = load_set_lookup()

    # Resolve dim_set
    dim_set_id = set_lookup.get(
        (set_year, publisher.lower(), set_name.lower(), subset_name.lower())
    )
    if not dim_set_id:
        raise click.ClickException("Set not found in dim_set.")

    # Process cards
    built_cards = []
    for row in rows:
        raw_team = canon(row["team_name"])
        team_id = normalize_team(raw_team, sport, team_lookup)

        if not team_id:
            raise click.ClickException(f"Unknown team: {raw_team}")

        card = build_card(dim_set_id, row, team_id)
        card = card.canonicalize()
        card._compute_checksum()

        built_cards.append(card)

    # Dry run
    if dry_run:
        click.echo(json.dumps([card_to_json(c) for c in built_cards], indent=2))
        click.echo(f"\nDry run complete. {len(built_cards)} cards processed.")
        return

    # Real ingest
    inserted = 0
    with transaction.atomic():
        for card in built_cards:
            try:
                card.save()
                inserted += 1
            except Exception:
                pass  # duplicate checksum

    click.echo(f"Ingest complete. {inserted} new cards inserted.")


if __name__ == "__main__":
    ingest_cards()
