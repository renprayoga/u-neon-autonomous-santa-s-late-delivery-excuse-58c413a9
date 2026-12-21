#!/usr/bin/env python3
"""Write Santa's one-line late-delivery excuse to /output/entry.txt.

Chosen from 16 candidates for a fresh twist that avoids the crowded
chimney / reindeer / GPS gags: the parcel's vague addressee turns the
whole street into rival claimants. Revised after a first run: the
setup was tightened ("just said" for "was addressed to") and the
payoff made present-tense ("is still campaigning"), so the joke is
still happening at the door as Santa speaks.
"""

import os
import sys

LINE = (
    "Ho ho ho, sorry I'm late — the parcel just said 'for the nice "
    "one,' and your whole street is still campaigning."
)
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line must not be whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != LINE:
        raise RuntimeError("written entry does not match the line")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
