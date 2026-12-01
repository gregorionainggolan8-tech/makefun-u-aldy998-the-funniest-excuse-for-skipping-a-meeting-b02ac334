#!/usr/bin/env python3
"""Write the funniest excuse for skipping a meeting to /output/entry.txt.

One fixed line, chosen for the deadpan comedy judge: a specific, true
detail (a smoke detector beeping at 3 a.m.) with a dry punch, in the voice
of something a person would actually say. Python 3 stdlib only, no network,
no model calls, no input. Deterministic: every run writes byte-identical
output.
"""

import os

EXCUSE = (
    "Sorry, I have to skip the meeting \u2014 my smoke detector started "
    "beeping at 3 a.m. and I've been negotiating with the ceiling ever since."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Gate validation: 1-140 characters, exactly one line, not only whitespace."""
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"excuse is {len(text)} characters, must be 1-140")
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must be exactly one line")
    if not text.strip():
        raise SystemExit("excuse must not be only whitespace")


def main() -> None:
    validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # Re-validate what was actually written, not just the string in memory.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EXCUSE:
        raise SystemExit("written output differs from the fixed excuse")
    validate(written)


if __name__ == "__main__":
    main()
