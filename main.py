#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes exactly one sentence (195 characters) to /output/entry.txt.
Deterministic: no clock, no randomness, no network.
"""

import os

ENTRY = (
    "The pager stayed silent for 11 months, so nobody noticed "
    "the alerting pipeline had died, and the first warning "
    "came when a customer found 41,000 checkouts worth $2 million "
    "had failed since March."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
