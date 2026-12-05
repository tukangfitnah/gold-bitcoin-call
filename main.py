#!/usr/bin/env python3
"""Write one researched gold-vs-Bitcoin store-of-value line to entry.txt.

The pick was chosen when this file was written (5 Dec 2026, ~23:50 WIB),
researched from live market data that evening. Running the program only
copies that fixed line into the output file, so the output is identical
on every run. The program is deterministic: it uses no clock, no
randomness, no network, and no input file, and it needs only the
Python standard library.
"""

import os
from pathlib import Path

# The pick is gold. A store of value must first hold value, and Bitcoin
# has halved in a year: roughly $42,000-$45,000 on 5 Dec 2026, down about
# 49% year to date and about 64% below its October 2025 record above
# $126,000, with forced selling and margin calls driving the latest leg
# down (about 15% in a single day). Gold, near $3,795/oz, is about 31%
# below its January 2026 peak near $5,478, yet central banks keep buying
# through every dip: net buyers for a 17th straight year, 289 tonnes in
# Q2 2026 alone (+62% year over year), with 45% of central banks planning
# to add reserves. Price-insensitive buyers put a floor under gold; no
# such buyer exists for Bitcoin. Fed rate-cut expectations also lower
# the opportunity cost of holding non-yielding gold.
ENTRY = (
    "Gold: Bitcoin halved in a year on forced selling, "
    "while central banks buy gold through every dip "
    "\u2014 a store of value must first hold value."
)


def output_directory() -> Path:
    """Return the output directory from MAKEFUN_OUTPUT_DIR, or /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


# Output contract: entry.txt holds exactly 138 characters, no trailing newline; sha256 80accc3b7bc510e184bab4e0d2961790598a29693249b7d7a35e8d778658cba5.
# Determinism is the point here: the same fixed line lands in the file, run after run.
def main() -> None:
    """Write ENTRY to entry.txt in the output directory, with no newline."""
    target = output_directory()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
