# mintcastiq_cli/dispatcher.py

"""
Dispatcher for MintCastIQ checklist parsers.

This module does NOT auto-detect vendors.
The vendor is ALWAYS provided explicitly via the CLI (-c / --checklist-type).

The dispatcher simply maps:
    vendor + file extension → parser function
"""

from pathlib import Path

# Vendor parsers
from .parser_beckett_txt import parse_beckett_txt
from  .parser_ludex import parse_ludex_txt
from .parser_topps import parse_topps_txt
from .parser_psa_excel import parse_psa_excel
from .parser_pricecharting_csv import parse_pricecharting_csv


# ------------------------------------------------------------
# Dispatcher
# ------------------------------------------------------------
def dispatch_parser(vendor: str, file_path: str):
    """
    Return the correct parser function for the given vendor and file extension.

    vendor: one of:
        beckett, topps, fanatics, ludex, psa, pricecharting

    file_path: path to the input file (.txt, .csv, .xlsx)
    """
    ext = Path(file_path).suffix.lower()

    # ----------------------------
    # Beckett TXT
    # ----------------------------
    if vendor == "beckett" and ext == ".txt":
        return parse_beckett_txt

    # ----------------------------
    # Ludex TXT (stub)
    # ----------------------------
    if vendor == "ludex" and ext == ".txt":
        return parse_ludex_txt

    # ----------------------------
    # Topps TXT (stub)
    # ----------------------------
    if vendor == "topps" and ext == ".txt":
        return parse_topps_txt

    # ----------------------------
    # PSA Excel (stub)
    # ----------------------------
    if vendor == "psa" and ext in (".xls", ".xlsx"):
        return parse_psa_excel

    # ----------------------------
    # PriceCharting CSV (stub)
    # ----------------------------
    if vendor == "pricecharting" and ext == ".csv":
        return parse_pricecharting_csv

    # ----------------------------
    # Unsupported combination
    # ----------------------------
    raise ValueError(
        f"No parser available for vendor='{vendor}', extension='{ext}'"
    )
