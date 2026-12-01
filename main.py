#!/usr/bin/env python3
"""Last Words at 1 Percent.

A phone speaks its final line as the battery reaches 1%, and this
program writes that one line to /output/entry.txt for the judge.
"""

from pathlib import Path

# The winning farewell: an exasperated phone, cut off mid-sentence.
LINE = (
    "Final words? Fine. The charger was right there the whole time. "
    "It was right there. It was RIGHT—"
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the chosen line, exactly as it stands, to the output file."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
