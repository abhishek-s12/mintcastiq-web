import json
from pathlib import Path

def write_json(output_path: Path, data):
    """
    Writes JSON output to a file.
    """
    with output_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
