import json

def normalize(s):
    if s is None:
        return None
    return s.strip().upper()

def build_json_from_flat_cards(
    cards,
    set_year,
    publisher,
    set_name,
    sport,
    dim_set_lookup
):
    """
    cards = output of BeckettParser.parse()
    dim_set_lookup = { subset_id: subset_name }
    """

    output = {
        "set_year": set_year,
        "publisher": normalize(publisher),
        "set_name": normalize(set_name),
        "sport": normalize(sport),
        "subsets": []
    }

    # subset_id → subset object
    subsets = {}

    for card in cards:
        sid = card["subset_id"]

        # Create subset if not exists
        if sid not in subsets:
            subsets[sid] = {
                "subset_id": sid,
                "subset_name": normalize(dim_set_lookup.get(sid)),
                "cards": []
            }

        subsets[sid]["cards"].append({
            "card_number": normalize(card.get("card_number")),  # optional for Beckett
            "player": normalize(card["player"]),
            "team": normalize(card["team"]),
            "raw": card["raw"],  # DO NOT NORMALIZE
        })

    # Convert dict → list
    output["subsets"] = list(subsets.values())

    return json.dumps(output, indent=2)
