import json
from django.db import connection
from django.utils import timezone


def ingest_json_to_staging(json_path):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    set_year = data.get("set_year")
    publisher = data.get("publisher")
    set_name = data.get("set_name")
    sport = data.get("sport")
    league = data.get("league")

    subsets = data.get("subsets", [])
    total_inserted = 0
    now = timezone.now()

    with connection.cursor() as cursor:
        for subset in subsets:
            subset_id = subset.get("subset_id")
            subset_name = subset.get("subset_name")

            for card in subset.get("cards", []):
                cursor.execute(
                    """
                    INSERT INTO stg_card (
                        set_year,
                        publisher,
                        set_name,
                        sport,
                        league,
                        subset_id,
                        subset_name,
                        card_number,
                        player,
                        team,
                        raw,
                        json_path,
                        loaded_at
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    [
                        set_year,
                        publisher,
                        set_name,
                        sport,
                        league,
                        subset_id,
                        subset_name,
                        card.get("card_number"),
                        card.get("player"),
                        card.get("team"),
                        card.get("raw"),
                        json_path,
                        now,
                    ],
                )
                total_inserted += 1

    return total_inserted


def ingest_json_dry_run(json_path, limit=20):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    subsets = data.get("subsets", [])
    rows = []

    for subset in subsets:
        sid = subset.get("subset_id")
        for card in subset.get("cards", []):
            rows.append({
                "subset_id": sid,
                "card_number": card.get("card_number"),
                "player": card.get("player"),
                "team": card.get("team"),
                "raw": card.get("raw"),
            })

    total = len(rows)
    preview = rows[:limit]

    print(f"[DRY RUN] JSON contains {total} rows.\n")
    for i, row in enumerate(preview, start=1):
        print(f"{i:02d}. subset_id={row['subset_id']} | "
              f"card_number={row['card_number']} | "
              f"player={row['player']} | "
              f"team={row['team']}")
        print(f"     raw: {row['raw']}\n")

    print("[DRY RUN] No rows were inserted.")
