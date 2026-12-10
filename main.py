#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes exactly one sentence (193 characters) to /output/entry.txt.
Deterministic: no clock, no randomness, no network.
"""

import os

ENTRY = (
    "The pager stayed silent for eleven months, so nobody noticed "
    "the alerting pipeline had died on a Tuesday, and the first warning "
    "came from a customer whose checkout had been failing since March."
)


def main() -> None:
    # Self-check: fail hard rather than emit an invalid entry.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(f"invalid entry: length {len(ENTRY)} chars, must be 1-200")
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise SystemExit("invalid entry: must not be empty or whitespace-padded")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise SystemExit(
            f"invalid entry: must be exactly one sentence "
            f"(one trailing period), found {ENTRY.count('.')} periods"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
