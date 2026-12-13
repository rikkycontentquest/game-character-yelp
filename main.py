"""One-line Yelp review from a game character (make.fun entry).

Writes the exact entry artifact (entry.txt, LF line endings) to
$MAKEFUN_OUTPUT_DIR (default /output). The review text itself must stay
byte-identical; only this code may be tidied.
"""

import os
from pathlib import Path

REVIEW = (
    "1 star. You sell 214 rat tails, buy nothing, skip my wedding cutscene, "
    "then leave me AFK in the rain. I have a family. Would not be summoned again."
)


def write_entry(out_dir: Path) -> Path:
    """Write REVIEW + trailing newline to entry.txt; return its path."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(REVIEW + "\n", encoding="utf-8", newline="\n")
    return path


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(out_dir)


if __name__ == "__main__":
    main()
