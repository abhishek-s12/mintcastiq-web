"""
Beckett TXT Checklist Parser (Deterministic, FK-aware)

Uses dim_set.raw_name to detect subset headers.
Outputs:
- subset_id (FK to dim_set)
- subset_name (canonical)
- raw_subset_name (optional)
"""

import logging
from typing import List, Dict, Any
import re

logger = logging.getLogger(__name__)
CARDNUM_RE = re.compile(r"^[0-9A-Za-z-]+$")


class BeckettParser:
    def __init__(self, dim_set_rows):
        """
        Build lookup:
            raw_name.lower() → (id, subset_name)
        """
        self.subset_lookup = {
            row.raw_name.strip().lower(): (row.id, row.subset_name)
            for row in dim_set_rows
            if row.raw_name
        }

        if not self.subset_lookup:
            logger.warning("BeckettParser initialized with empty subset lookup.")

    def parse(self, lines: List[str]) -> List[Dict[str, Any]]:
        current_subset_id = None
        current_subset_name = None
        cards: List[Dict[str, Any]] = []

        for raw_line in lines:
            line = raw_line.strip()
            if not line:
                continue

            lower = line.lower()

            # ----------------------------------------------------------
            # Subset header detection (exact match to raw_name)
            # ----------------------------------------------------------
            if lower in self.subset_lookup:
                current_subset_id, current_subset_name = self.subset_lookup[lower]
                continue

            # ----------------------------------------------------------
            # Card line detection
            # ----------------------------------------------------------
            if "," in line and current_subset_id:
                try:
                    left, team_raw = [x.strip() for x in line.split(",", 1)]
                except ValueError:
                    logger.warning(f"Malformed card line: {line}")
                    continue

                team_parts = [x.strip() for x in team_raw.split(",")]
                team = team_parts[0]
                tags = team_parts[1:] if len(team_parts) > 1 else []

                parts = left.split(" ", 1)
                if len(parts) == 2 and CARDNUM_RE.match(parts[0]):
                    card_number = parts[0]
                    player = parts[1]
                else:
                    card_number = None
                    player = left

                cards.append({
                    "subset_id": current_subset_id,          # FK to dim_set
                    "subset_name": current_subset_name,      # canonical
                    "raw_subset_name": lower,                # optional
                    "card_number": card_number,
                    "player": player,
                    "team": team,
                    "tags": tags,
                    "raw": line,
                })

        return cards


def parse_beckett_file(lines: List[str], dim_set_rows) -> List[Dict[str, Any]]:
    parser = BeckettParser(dim_set_rows)
    return parser.parse(lines)
