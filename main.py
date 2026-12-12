#!/usr/bin/env python3
"""Write one line - the funniest excuse for being late - to /output/entry.txt.

Deterministic: no randomness, no clock, no network. The entry is a single
fixed line of text, at most 120 characters.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120

ENTRY = (
    "My dog ate my car keys, then buried them, then looked me dead "
    "in the eye and denied everything."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
