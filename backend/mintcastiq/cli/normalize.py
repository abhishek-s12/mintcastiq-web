from .preprocess import ascii_fold

def normalize_rows(rows):
    normalized = []

    for row in rows:
        normalized.append({
            "section": ascii_fold(row.get("subset", "")),
            "number": row["number"],
            "player": ascii_fold(row["player"]),
            "team": ascii_fold(row["team"]),
            "flags": row.get("flags", []),
            "raw": ascii_fold(row["raw"]),
        })

    return normalized
