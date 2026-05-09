import re

# Card line: number, player, team/flags
CARD_RE = re.compile(
    r"^([0-9A-Za-z]+)\s+(.+?),\s+(.+)$"
)

# Subset detection (strict)
SUBSET_RE = [
    re.compile(r"^Base Set\b", re.I),
    re.compile(r"^Base[- ]+(.*)$", re.I),
    re.compile(r"^Checklist\b", re.I),
    re.compile(r"^Veterans\b", re.I),
    re.compile(r"^Rookies\b", re.I),
    re.compile(r"^Inserts?\b", re.I),
]

# Parallel detection (singular or plural)
PARALLELS_START_RE = re.compile(r"^Parallel(s)?\b", re.I)


def detect_subset(line: str) -> str | None:
    """
    Detect subset headers from vendor formats.
    Returns the subset name or None.
    """
    for pattern in SUBSET_RE:
        m = pattern.match(line)
        if m:
            if m.lastindex == 1:
                return m.group(1).strip()
            return line.strip()
    return None


def parse_cleaned_lines(lines: list[str]):
    """
    Parse cleaned vendor lines into MintCastIQ flat card rows.
    Produces raw structured rows with NO normalization.
    """
    subset = None
    cards = []
    mode = None  # None, "parallels", "cards"

    for line in lines:

        # Detect subset headers
        maybe_subset = detect_subset(line)
        if maybe_subset:
            subset = maybe_subset
            mode = None
            continue

        # Detect parallels block start
        if PARALLELS_START_RE.match(line):
            mode = "parallels"
            continue

        # Detect card lines
        if CARD_RE.match(line):
            mode = "cards"

        # Inside CARDS block
        if mode == "cards":
            m = CARD_RE.match(line)
            if m:
                number = m.group(1)
                player = m.group(2)
                team_and_flags = m.group(3)

                cards.append(
                    {
                        "subset": subset,
                        "number": number,
                        "player": player,
                        "team_and_flags": team_and_flags,
                        "raw": line,
                    }
                )
            continue

    return cards
