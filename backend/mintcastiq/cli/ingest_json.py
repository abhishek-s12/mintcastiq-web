import json
from django.db import connection

def ingest_json_to_staging(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    subsets = data.get("subsets", [])
    total_inserted = 0

    with connection.cursor() as cursor:
        for subset in subsets:
            subset_id = subset["subset_id"]

            for card in subset["cards"]:
                cursor.execute(
                    """
                    INSERT INTO stg_card (subset_id, card_number, player, team, raw)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    [
                        subset_id,
                        card.get("card_number"),
                        card["player"],
                        card["team"],
                        card["raw"],
                    ],
                )
                total_inserted += 1

    return total_inserted
