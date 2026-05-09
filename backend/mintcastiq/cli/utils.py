# mintcastiq_cli/utils.py

"""
Utility functions for MintCastIQ CLI:
- dim_set lookup
- team alias lookup
- team normalization
"""

from mintcastiq.models.dim_set import DimSet
from mintcastiq.models.ref_team_alias import TeamAlias


# ------------------------------------------------------------
# dim_set Lookup
# ------------------------------------------------------------
def load_dim_set_lookup(sport, set_year, publisher, set_name):
    """
    Build lookup:
        (set_year, publisher_lower, set_name_lower, subset_name_lower) → dim_set_id

    This is the authoritative mapping used by all parsers.
    """
    lookup = {}

    qs = DimSet.objects.filter(
        sport=sport,
        set_year=set_year,
        publisher=publisher,
        set_name=set_name,
    ).values("id", "set_year", "publisher", "set_name", "subset_name")

    for row in qs:
        key = (
            row["set_year"],
            row["publisher"].lower(),
            row["set_name"].lower(),
            (row["subset_name"] or "").lower(),
        )
        lookup[key] = row["id"]

    return lookup


# ------------------------------------------------------------
# Team Alias Lookup
# ------------------------------------------------------------
def load_team_lookup():
    """
    Build lookup:
        (sport, alias_lower) → team_id

    This allows the parser to resolve team names from TXT/CSV/Excel
    into canonical team IDs.
    """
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


# ------------------------------------------------------------
# Team Normalization
# ------------------------------------------------------------
def normalize_team(sport, team_name, team_lookup, logger, raw_line):
    """
    Convert a team name from the checklist into a canonical team_id.

    Logs an error and returns None if the team cannot be resolved.
    """
    key = (sport, team_name.lower())
    team_id = team_lookup.get(key)

    if not team_id:
        logger.error(f"Unknown team: '{team_name}' | raw='{raw_line}'")
        return None

    return team_id
