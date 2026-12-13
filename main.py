#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes a single original Yelp-style review line, in the voice of a tired
wallet rating the person who keeps emptying it, to /output/entry.txt.
Pure Python standard library, no network, deterministic.
"""

import os
import sys

ENTRY = (
    "1 star. He buys a $60 lamp at 2 a.m., pays for a gym he hasn't "
    "visited since spring, and I'm the one left holding the receipts. "
    "Would not recommend."
)


def main() -> int:
    # Gate check: the entry must be exactly one line of 1-199 characters,
    # and not only whitespace, or the sealed scorer rejects it.
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 199:
        print(f"entry is {len(ENTRY)} characters, must be 1-199", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
