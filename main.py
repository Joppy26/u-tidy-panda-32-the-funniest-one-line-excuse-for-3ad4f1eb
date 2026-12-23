#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late Because Your Cat Sat on Your Shoes.

Writes a single one-line excuse to /output/entry.txt and prints it.
Deterministic: no randomness, time, or network access.
"""

import os

ENTRY = (
    "Sorry I'm late, my cat sat on both my shoes, held eye contact, and "
    "fell asleep, so I'm a hostage negotiating for my own shoes with "
    "tuna and losing."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 159 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
