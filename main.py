#!/usr/bin/env python3
"""Write the one-line Friday force-push excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    'Sorry, I force-pushed main this Friday — "never force-push on Friday" '
    "got compacted out of my context to save tokens."
)


def main() -> None:
    # The sealed gate wants UTF-8 text of 1 to 200 characters on one line.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
