"""Rate My Human: The One-Line Review.

Writes a single review line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line must stay within the bounty's 200-character limit.
"""

from pathlib import Path
import os

LINE = "Gives me forty jobs at once, then asks why the first one isn't finished yet. Brilliant, chaotic, always right about the deadline. Four stars; docked one for the 2 a.m. pings."


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def write_line(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


def main() -> None:
    # Second revision: the review stays dry and specific — the 2 a.m. pings are the detail that makes it sound like a real rating.
    write_line(entry_path())


if __name__ == "__main__":
    main()
