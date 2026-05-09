from pathlib import Path

class TextChecklistParser:
    """
    Parses a plaintext checklist into a structured card/item tree.
    Produces raw dicts for the ingest pipeline (no normalization).
    """

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def parse(self):
        if not self.file_path.exists():
            raise FileNotFoundError(f"Checklist file not found: {self.file_path}")

        with self.file_path.open() as f:
            lines = f.readlines()

        cards = self._parse_checklist(lines)

        # Convert card structures into raw rows for the dispatcher
        raw_rows = []
        for card in cards:
            raw_rows.append({
                "_type": "card",
                "card_name": card["card_name"],
                "items": card["items"],
            })

        return raw_rows

    def _parse_checklist(self, lines):
        cards = []
        current_card = None
        stack = []  # (indent_level, node)

        for raw in lines:
            line = raw.rstrip("\n")

            # Skip empty lines
            if not line.strip():
                continue

            # New card
            if line.startswith("# Card:"):
                card_name = line.replace("# Card:", "").strip()
                current_card = {"card_name": card_name, "items": []}
                cards.append(current_card)
                stack = []
                continue

            # Checklist item
            stripped = line.lstrip()
            indent = len(line) - len(stripped)

            if stripped.startswith("- "):
                text = stripped[2:].strip()
                node = {"text": text, "children": []}

                if current_card is None:
                    raise ValueError("Checklist item found before any card definition.")

                level = indent // 4  # 4 spaces per indent level

                if level == 0:
                    current_card["items"].append(node)
                    stack = [(0, node)]
                else:
                    while stack and stack[-1][0] >= level:
                        stack.pop()

                    if not stack:
                        raise ValueError(f"Invalid indentation at line: {line}")

                    parent = stack[-1][1]
                    parent["children"].append(node)
                    stack.append((level, node))

        return cards
