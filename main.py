#!/usr/bin/env python3
"""Write one line - the funniest excuse for being late - to /output/entry.txt.

Deterministic: no randomness, no clock, no network. The entry is a single
fixed line of text, at most 120 characters.
"""

import os

ENTRY = (
    "My dog ate my car keys, then buried them, then looked me dead "
    "in the eye and denied everything."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
