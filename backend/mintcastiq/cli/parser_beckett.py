import re
from pathlib import Path

CARD_LINE_RE = re.compile(
    r"^(?P<number>\d+)\s+(?P<player>[^,]+),\s+(?P<team>[^()]+)(?P<flags>.*)$"
)

FLAG_RE = re.compile(r"\(([^)]+)\)")
RC_RE = re.compile(r"\bRC\b")


class BeckettChecklistParser:
    """
    Parses Beckett-style baseball card checklists into a flat list of card objects.
    """

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def parse(self):
        if not self.file_path.exists():
            raise FileNotFoundError(f"Checklist file not found: {self.file_path}")

        with self.file_path.open() as f:
            lines = [line.strip() for line in f.readlines()]

        cards = []
        current_section = None

        for line in lines:
            if not line:
                continue

            # Detect section headers
            if self._is_section_header(line):
                current_section = self._normalize_section(line)
                continue

            # Detect card lines
            match = CARD_LINE_RE.match(line)
            if match:
                card = self._parse_card_line(match, line, current_section)
                cards.append(card)

        return cards

    def _is_section_header(self, line):
        """
        Detects valid section headers in Beckett checklists.
        """

        # Explicit known section starters
        if line.startswith(("Base Set", "Base –", "Base -", "Variations", "Parallels")):
            return True

        # Reject anything that is obviously NOT a section
        if any(token in line for token in [
            "Shop for", "Exclusive", "cards", "/", "Hobby", "Retail", "Fanatics"
        ]):
            return False

        # Reject card lines (contain comma or start with number)
        if "," in line:
            return False
        if line[:1].isdigit():
            return False

        # Accept lines that look like section names
        if line.istitle() and len(line.split()) <= 5:
            return True

        return False

    def _normalize_section(self, line):
        return line.replace("Base – ", "").replace("Base - ", "").strip()

    def _parse_card_line(self, match, raw, section):
        number = int(match.group("number"))
        player = match.group("player").strip()
        team = match.group("team").strip()

        flags = []

        # Extract flags in parentheses
        for f in FLAG_RE.findall(match.group("flags")):
            flags.append(f.strip())

        # RC flag
        if RC_RE.search(raw):
            flags.append("RC")

        return {
            "section": section,
            "number": number,
            "player": player,
            "team": team,
            "flags": flags,
            "raw": raw,
        }
