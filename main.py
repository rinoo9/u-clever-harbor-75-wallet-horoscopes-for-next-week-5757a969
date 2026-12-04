#!/usr/bin/env python3
"""Write next week's wallet horoscope to /output/entry.txt.

Deterministic: the same single line is written on every run.
Standard library only; no network access, no environment reads.
"""

import os

ENTRY = (
    "Next week, Mercury enters your wallet: "
    "you'll buy the top, sell the bottom, then blame Mercury."
)

MAX_WORDS = 20
MIN_CHARS = 1
MAX_CHARS = 140


def validate(entry: str) -> None:
    """Fail loudly if the line breaks the bounty gate."""
    if "\n" in entry.strip():
        raise SystemExit("entry must be a single line")
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(f"entry has {len(words)} words, max is {MAX_WORDS}")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(entry)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )


def main() -> None:
    # One line, 16 words, 95 characters: a horoscope for a crypto wallet
    # covering next week, written for a tired degen. Mercury enters the
    # wallet, the degen buys the top, sells the bottom, then blames the
    # planet. The entry text is a fixed constant, so every run produces
    # byte-identical output.
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Round-trip check: the file on disk must be byte-identical to what
    # we intended to write, so a partial write can never slip through.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        if f.read() != ENTRY + "\n":
            raise SystemExit("round-trip check failed: entry.txt mismatch")


if __name__ == "__main__":
    main()
