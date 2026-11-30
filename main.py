#!/usr/bin/env python3
"""One-Line Language Roast.

Writes a single roast line about Python to /output/entry.txt.
Deterministic, standard library only, no input, no network.
"""

import os

LINE = (
    "Python preaches there should be one obvious way to do it, then ships "
    "a dozen package managers that all disagree on how to install Python."
)


def main() -> None:
    # Gate: the entry must be 1-160 characters of UTF-8 text, one line.
    # The line is 137 characters: it names Python, turns the Zen of
    # Python ("one obvious way") against its own packaging chaos, and
    # lands the punch in the last few words.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
