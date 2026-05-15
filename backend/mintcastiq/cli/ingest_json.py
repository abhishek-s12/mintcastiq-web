import json
from django.db import connection

def ingest_json_to_staging(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    set_year = data.get("set_year")
    publisher = data.get("publisher")
    set_name = data.get("set_name")
    sport = data.get("sport")

    subsets = data.get("subsets", [])
    total_inserted = 0

    with connection.cursor() as cursor:
        for subset in subsets:
            subset_id = subset["subset_id"]
            subset_name = subset["subset_name"]

            for card in subset["cards"]:
                cursor.execute(
                    """
                    INSERT INTO stg_card (
                        set_year, 
                        publisher, 
                        set_name, 
                        sport, 
                        subset_id, 
                        subset_name, 
                        card_number, 
                        player, 
                        team, 
                        raw, 
                        json_path
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    [
                        set_year,
                        publisher,
                        set_name,
                        sport,
                        subset_id,
                        subset_name,
                        card.get("card_number"),
                        card["player"],
                        card["team"],
                        card["raw"],
                        json_path
                    ],
                )
                total_inserted += 1

    return total_inserted

def ingest_json_dry_run(json_path, limit=20):
    """
    Dry-run mode: load JSON and print the first N rows that would be inserted.
    Does NOT write to the database.
    """
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    subsets = data.get("subsets", [])
    rows = []

    for subset in subsets:
        sid = subset["subset_id"]
        for card in subset["cards"]:
            rows.append({
                "subset_id": sid,
                "card_number": card.get("card_number"),
                "player": card["player"],
                "team": card["team"],
                "raw": card["raw"],
            })

    total = len(rows)
    preview = rows[:limit]

    print(f"[DRY RUN] JSON contains {total} rows.")
    print(f"Showing first {len(preview)} rows:\n")

    for i, row in enumerate(preview, start=1):
        print(f"{i:02d}. subset_id={row['subset_id']} | "
              f"card_number={row['card_number']} | "
              f"player={row['player']} | "
              f"team={row['team']}")
        print(f"     raw: {row['raw']}\n")

    print("[DRY RUN] No rows were inserted.")