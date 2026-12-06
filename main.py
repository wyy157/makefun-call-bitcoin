#!/usr/bin/env python3
"""make.fun entry: Call the Bitcoin number.

Writes the entry (a definite Bitcoin price for 00:00 UTC on 8 December 2026
plus one sentence of reasoning) to /output/entry.txt.
"""
import os

# Entry text -- 129 characters (counted by hand), within the 1-280 gate.
ENTRY = "$44,600. Bitcoin bounced off $42,877 support and year-end spot-ETF inflows should carry it past $44,493 to $44,600 by December 8."


def main():
    # Competition gate: the entry must be 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry length out of gate: {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
