# mintcastiq_cli/dispatcher.py

"""
Dispatcher for MintCastIQ vendor parsers.

This module:
- Loads the input file
- Selects the correct vendor parser
- Returns parsed card rows (list of dicts)
"""

from pathlib import Path
from typing import List, Dict, Any

from mintcastiq.cli.parser_beckett_txt import parse_beckett_file


def dispatch_parse(input_path: Path, vendor: str, dim_set_rows) -> List[Dict[str, Any]]:
    """
    Deterministically dispatch to the correct vendor parser.

    Args:
        input_path: Path to the raw checklist file
        vendor: Vendor name ("beckett", "ludex", etc.)
        dim_set_rows: Django queryset/list of DimSet rows

    Returns:
        List of parsed card dictionaries
    """

    # ------------------------------------------------------------
    # 1. Load file lines
    # ------------------------------------------------------------
    with open(input_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # ------------------------------------------------------------
    # 2. Vendor dispatch
    # ------------------------------------------------------------
    vendor = vendor.lower()

    if vendor == "beckett":
        return parse_beckett_file(lines, dim_set_rows)

    # ------------------------------------------------------------
    # 3. Unsupported vendor
    # ------------------------------------------------------------
    raise ValueError(f"Unsupported vendor: {vendor}")
