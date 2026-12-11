#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — make.fun entry.

Writes a single line (max 200 characters) to /output/entry.txt.
Python 3.13, standard library only.
"""

from pathlib import Path

EXCUSE = "Got stuck behind a hearse. Overtaking felt rude."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
