"""
Dispatcher for MintCastIQ vendor parsers.
"""

from pathlib import Path
from typing import List, Dict, Any

from mintcastiq.cli.parser_beckett_txt import parse_beckett_file


def dispatch_parse(
    input_path: Path,
    vendor: str,
    dim_set_rows,
) -> List[Dict[str, Any]]:

    with open(input_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    vendor = vendor.lower()

    if vendor == "beckett":
        return parse_beckett_file(lines, dim_set_rows)

    raise ValueError(f"Unsupported vendor: {vendor}")
