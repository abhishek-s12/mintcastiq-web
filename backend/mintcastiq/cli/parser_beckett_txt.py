"""
Beckett TXT Checklist Parser (Deterministic)

Rules:
- Subset boundaries come ONLY from dim_set.raw_name (lowercased).
- A subset header is a line that exactly matches a raw_name.
- Card lines must contain a comma separating player and team.
- Noise lines (eBay, Shop For, etc.) are ignored.
"""

import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)


class BeckettParser:
    """
    Deterministic Beckett TXT checklist parser.
    """

    def __init__(self, dim_set_rows):
        """
        Build a lookup of subset header → subset_id.

        Example:
            "base set" → 123
            "rookies"  → 124
        """
        self.subset_lookup = {
            row.raw_name.strip().lower(): row.id
            for row in dim_set_rows
            if row.raw_name
        }

        if not self.subset_lookup:
            logger.warning("BeckettParser initialized with empty subset lookup.")

    # ------------------------------------------------------------------
    # Main parse loop
    # ------------------------------------------------------------------
    def parse(self, lines: List[str]) -> List[Dict[str, Any]]:
        """
        Parse raw TXT lines into card objects.

        Returns:
            [
                {
                    "subset_id": int,
                    "player": str,
                    "team": str,
                    "raw": str,
                },
                ...
            ]
        """
        current_subset_id = None
        cards: List[Dict[str, Any]] = []

        for raw_line in lines:
            line = raw_line.strip()

            if not line:
                continue

            lower = line.lower()

            # ----------------------------------------------------------
            # Noise filtering
            # ----------------------------------------------------------
            if "ebay" in lower or "shop for" in lower:
                logger.debug(f"Ignoring noise line: {line}")
                continue

            # ----------------------------------------------------------
            # Subset header detection
            # ----------------------------------------------------------
            if lower in self.subset_lookup:
                current_subset_id = self.subset_lookup[lower]
                logger.debug(f"Detected subset header '{line}' → ID {current_subset_id}")
                continue

            # ----------------------------------------------------------
            # Card line detection
            # ----------------------------------------------------------
            if "," in line and current_subset_id:
                try:
                    player, team = [x.strip() for x in line.split(",", 1)]
                except ValueError:
                    logger.warning(f"Malformed card line (cannot split): {line}")
                    continue

                cards.append({
                    "subset_id": current_subset_id,
                    "player": player,
                    "team": team,
                    "raw": line,
                })
                continue

            # ----------------------------------------------------------
            # Unclassified line
            # ----------------------------------------------------------
            logger.debug(f"Ignoring unclassified line: {line}")

        return cards


# ----------------------------------------------------------------------
# Backwards-compatible wrapper for CLI
# ----------------------------------------------------------------------
def parse_beckett_file(lines: List[str], dim_set_rows) -> List[Dict[str, Any]]:
    """
    Backwards-compatible wrapper used by the CLI dispatcher.
    """
    parser = BeckettParser(dim_set_rows)
    return parser.parse(lines)


