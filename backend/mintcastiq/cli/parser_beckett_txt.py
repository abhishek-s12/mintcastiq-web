print("LOADING parser_beckett_text.py")

import logging

logger = logging.getLogger(__name__)

class BeckettParser:
    """
    Deterministic Beckett TXT checklist parser.
    Subset boundaries come ONLY from dim_set.raw_name.
    """

    def __init__(self, dim_set_rows):
        self.subset_lookup = {
            row.raw_name.strip().lower(): row.id
            for row in dim_set_rows
            if row.raw_name
        }

    def parse(self, lines):
        current_subset_id = None
        cards = []

        for raw_line in lines:
            line = raw_line.strip()

            if not line:
                continue

            lower = line.lower()

            # Skip Beckett noise
            if "ebay" in lower or "shop for" in lower:
                continue

            # Subset header match
            if lower in self.subset_lookup:
                current_subset_id = self.subset_lookup[lower]
                continue

            # Card line
            if "," in line and current_subset_id:
                player, team = [x.strip() for x in line.split(",", 1)]
                cards.append({
                    "subset_id": current_subset_id,
                    "player": player,
                    "team": team,
                    "raw": line,
                })
                continue

        return cards


# ----------------------------------------------------------------------
# Backwards-compatible wrapper for CLI
# ----------------------------------------------------------------------
def parse_beckett_file(lines, dim_set_rows):
    parser = BeckettParser(dim_set_rows)
    return parser.parse(lines)
