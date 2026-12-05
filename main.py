#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry writer.

Writes exactly one original one-line joke (plain text, single line,
max 280 characters) to /output/entry.txt. Deterministic: the same
joke is written on every run. Standard library only.
"""

import os

JOKE = (
    "My AI sous-chef promised a 12-course dinner in 20 minutes, "
    "then plated course one: 24 rubber duckies arranged in a spiral "
    "on my good wedding china."
)


def main() -> None:
    line = JOKE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
