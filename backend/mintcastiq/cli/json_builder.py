import json
from collections import defaultdict


def build_json_from_flat_cards(cards, set_year, publisher, set_name, sport, dim_set_rows):
    # Build lookup: id → canonical subset_name
    subset_lookup = {row.id: row.subset_name for row in dim_set_rows}

    grouped = defaultdict(list)

    for c in cards:
        sid = c["subset_id"]
        grouped[sid].append({
            "card_number": c["card_number"],
            "player": c["player"],
            "team": c["team"],
            "tags": c.get("tags", []),
            "raw": c["raw"],
        })

    subsets = []
    for sid, card_list in grouped.items():
        subsets.append({
            "subset_id": sid,
            "subset_name": subset_lookup.get(sid),
            "cards": card_list,
        })

    return json.dumps({
        "set_year": set_year,
        "publisher": publisher,
        "set_name": set_name,
        "sport": sport,
        "subsets": subsets,
    }, indent=2)
