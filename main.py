#!/usr/bin/env python3
"""Grandpa's Funniest One-Liner — make.fun entry.

Writes one grandpa-voiced one-liner to /output/entry.txt
(falling back to ./entry.txt) and prints it.
"""

import os

ENTRY = (
    "I won five dollars on a scratch ticket, so dinner's on me — eat quick "
    "before your grandma finds out we're rich and starts a savings plan."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
