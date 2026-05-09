import unicodedata
import re
from pathlib import Path


def ascii_fold(text: str) -> str:
    """
    Convert Unicode text to closest ASCII equivalent.
    Removes accents, smart quotes, em-dashes, homoglyphs, etc.
    """
    if not text:
        return ""
    # Normalize (decompose accents)
    text = unicodedata.normalize("NFKD", text)
    # Strip ALL non-ASCII characters
    return text.encode("ascii", "ignore").decode("ascii")


def preprocess_raw_file(path: Path) -> list[str]:
    """
    Read a raw vendor checklist file and return a list of cleaned,
    ASCII-normalized lines. This is the universal pre-ingest step.
    """
    cleaned = []

    with path.open("r", encoding="utf-8", errors="ignore") as f:
        for raw in f:
            line = raw.rstrip("\n")

            # Normalize + strip Unicode
            line = ascii_fold(line)

            # Normalize whitespace
            line = re.sub(r"\s+", " ", line).strip()

            if line:
                cleaned.append(line)

    return cleaned
