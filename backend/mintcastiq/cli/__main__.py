import argparse
import json
from pathlib import Path

from .preprocess import preprocess_raw_file
from .parser_vendor import parse_cleaned_lines
from .normalize import normalize_rows
from .schema import validate_checklist
from .writers import write_json
from .dispatcher import dispatch_parser

def main():
    parser = argparse.ArgumentParser(description="MintCastIQ Checklist Parser")

    parser.add_argument("input", type=Path, help="Input checklist file")
    parser.add_argument("-o", "--output", type=Path, help="Output JSON file")

    parser.add_argument("--validate-only", action="store_true",
                        help="Validate checklist but do not write output")

    parser.add_argument("--pretty", action="store_true",
                        help="Pretty-print normalized JSON to stdout")

    parser.add_argument("--schema", action="store_true",
                        help="Validate against schema and show errors")

    args = parser.parse_args()

    # ------------------------------------------------------------
    # 1. Parse + Normalize
    # ------------------------------------------------------------
    raw_rows = dispatch_parse(args.input)
    normalized = normalize_rows(raw_rows)

    # ------------------------------------------------------------
    # 2. Schema validation (if requested)
    # ------------------------------------------------------------
    if args.schema or args.validate_only:
        validate_checklist(normalized)
        print("Schema validation passed.")

    # ------------------------------------------------------------
    # 3. Pretty-print mode
    # ------------------------------------------------------------
    if args.pretty:
        print(json.dumps(normalized, indent=4))
        return

    # ------------------------------------------------------------
    # 4. Validate-only mode (no output)
    # ------------------------------------------------------------
    if args.validate_only:
        return

    # ------------------------------------------------------------
    # 5. Normal output mode
    # ------------------------------------------------------------
    if not args.output:
        raise ValueError(
            "Output file required unless using --pretty or --validate-only"
        )

    write_json(args.output, normalized)
    print(f"Wrote normalized checklist to {args.output}")
