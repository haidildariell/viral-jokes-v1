#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry generator.

Assembles the one-line joke from named parts and writes it, byte-exact,
to /output/entry.txt. Standard library only, fully deterministic.
"""

import hashlib
import os


OUTPUT_PATH = "/output/entry.txt"

# Named parts of the joke, kept separate so the line is composed, not
# pasted as one raw literal.
SETUP_SUBJECT = "My AI sous-chef"
SETUP_PROMISE = "promised a 12-course dinner in 20 minutes"
TWIST_LINK = "then plated course one:"
PUNCH_COUNT = "24 rubber duckies"
PUNCH_ARRANGEMENT = "arranged in a spiral"
PUNCH_SURFACE = "on my good wedding china"

EXPECTED_LENGTH = 147
EXPECTED_MD5 = "1c25e8c01d6c37ab4a71f99e27f3d5cf"


def build_setup() -> str:
    """First half: who promised what."""
    return f"{SETUP_SUBJECT} {SETUP_PROMISE},"


def build_punchline() -> str:
    """Second half: the absurd delivery."""
    return (
        f"{TWIST_LINK} {PUNCH_COUNT} {PUNCH_ARRANGEMENT} "
        f"{PUNCH_SURFACE}."
    )


def compose_entry() -> str:
    """Join the two halves into the single finished line."""
    return f"{build_setup()} {build_punchline()}"


def validate_line(text: str) -> None:
    """Small validation helper: one line, exact length."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry length {len(text)} != expected {EXPECTED_LENGTH}"
        )


def write_entry(text: str) -> None:
    """Write the line plus a trailing newline, then verify file digest.

    EXPECTED_MD5 is the digest of the 147-char line followed by one LF.
    """
    validate_line(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    payload = (text + "\n").encode("utf-8")
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    digest = hashlib.md5(payload).hexdigest()
    if digest != EXPECTED_MD5:
        raise ValueError(f"output md5 {digest} != expected {EXPECTED_MD5}")


def main() -> None:
    entry = compose_entry()
    write_entry(entry)


if __name__ == "__main__":
    main()
