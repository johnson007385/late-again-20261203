#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry (program/v1).

Writes the funniest one-line excuse for being late to work to
/output/entry.txt. Deterministic and keyless: Python standard library
only, no network, no randomness, no clock, no environment input.

The gate, from the kit's RULES.txt: /output/entry.txt must be UTF-8
text of 1 to 159 characters, not only white space. The brief also
wants a single line under 160 characters, so the program checks the
line has no line breaks before writing.

Why this excuse: the premise is fresh — no alarm, no traffic, no
dog — a smart fridge holding its owner hostage over the milk. It
keeps a straight face, sounds like something a person would actually
tell a boss while stretching the truth, and lands its laugh in the
words themselves, with nothing after it to explain.
"""

import os
import sys

EXCUSE = (
    "My smart fridge locked me in a negotiation about the milk, "
    "and I lost."
)

MAX_CHARS = 159


def check(text):
    """Enforce the competition gate and the one-line brief."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit"
                         % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 32 for c in text):
        raise ValueError("entry contains control characters")
    # The judge rewards a fresh premise: never the alarm, the
    # traffic or the dog.
    lowered = text.lower()
    for stale in ("alarm", "traffic", "dog"):
        if stale in lowered:
            raise ValueError("excuse uses the stale %s premise" % stale)
    text.encode("utf-8")


def main():
    check(EXCUSE)
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != EXCUSE:
            raise ValueError("written entry differs from the checked excuse")
    return 0


if __name__ == "__main__":
    sys.exit(main())
