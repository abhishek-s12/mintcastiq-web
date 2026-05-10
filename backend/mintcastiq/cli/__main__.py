"""
MintCastIQ CLI Entrypoint

This module provides the command-line interface for parsing, normalizing,
validating, and exporting MintCastIQ checklist data. It is intentionally
minimal and delegates all real work to the dispatcher and supporting modules.
"""

import argparse
import json
from pathlib import Path

from .dispatcher import dispatch_parser
from .normalize import normalize_rows
from .schema import validate_checklist
from .writers import write_json


def build_arg_parser() -> argparse.ArgumentParser:
    """
    Construct and return the top-level argument parser.
    """
    parser = argparse.ArgumentParser(
        description="MintCastIQ Checklist Parser",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )

    parser.add_argument(
        "input",
        type=Path,
        help="Input checklist file (TXT, CSV, XLSX, etc.)"
    )

    parser.add_argument(
        "-o", "--output",
        type=Path,
        help="Output JSON file (required unless using --pretty or --validate-only)"
    )

    parser.add_argument(
        "--validate-only",
        action="store_true",
        help="Validate checklist but do not write output"
    )

    parser.add_argument(
        "--pretty",
        action="store_true",
        help="Pretty-print normalized JSON to stdout"
    )

    parser.add_argument(
        "--schema",
        action="store_true",
        help="Validate against schema and show errors"
    )

    return parser


def main() -> None:
    """
    Main CLI entrypoint.
    Performs the following deterministic sequence:

    1. Parse CLI arguments
    2. Dispatch to the correct vendor parser
    3. Normalize rows into canonical MintCastIQ format
    4. Optionally validate against schema
    5. Optionally pretty-print
    6. Optionally write JSON output
    """
    parser = build_arg_parser()
    args = parser.parse_args()

    # ------------------------------------------------------------
    # 1. Parse input file via dispatcher
    # ------------------------------------------------------------
    try:
        raw_rows = dispatch_parser(args.input, args.company)
    except Exception as exc:
        raise RuntimeError(f"Failed to parse input file '{args.input}': {exc}") from exc

    # ------------------------------------------------------------
    # 2. Normalize rows
    # ------------------------------------------------------------
    try:
        normalized = normalize_rows(raw_rows)
    except Exception as exc:
        raise RuntimeError(f"Normalization failed: {exc}") from exc

    # ------------------------------------------------------------
    # 3. Schema validation (if requested)
    # ------------------------------------------------------------
    if args.schema or args.validate_only:
        try:
            validate_checklist(normalized)
            print("Schema validation passed.")
        except Exception as exc:
            raise RuntimeError(f"Schema validation failed: {exc}") from exc

    # ------------------------------------------------------------
    # 4. Pretty-print mode
    # ------------------------------------------------------------
    if args.pretty:
        print(json.dumps(normalized, indent=4))
        return

    # ------------------------------------------------------------
    # 5. Validate-only mode (no output)
    # ------------------------------------------------------------
    if args.validate_only:
        return

    # ------------------------------------------------------------
    # 6. Normal output mode
    # ------------------------------------------------------------
    if not args.output:
        raise ValueError(
            "Output file required unless using --pretty or --validate-only"
        )

    try:
        write_json(args.output, normalized)
        print(f"Wrote normalized checklist to {args.output}")
    except Exception as exc:
        raise RuntimeError(f"Failed to write output file '{args.output}': {exc}") from exc
