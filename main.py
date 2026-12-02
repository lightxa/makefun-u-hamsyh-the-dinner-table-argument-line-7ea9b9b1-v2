#!/usr/bin/env python3
"""The Dinner Table Argument Line (variant 2).

Writes one sharp, funny sentence arguing an unpopular food opinion to
/output/entry.txt, per the make.fun program/v1 harness contract.

The line: ice cubes are just frozen tap water the restaurant sells
you by the glass, with the counted detail of the glass already half
empty before the first sip as the proof. One sentence, plain text,
no network, pure stdlib, deterministic. Genuinely different from the
first entry (pasta and cutlery): different food, different argument,
different image.
"""

import os
import sys

# The entry line. Exactly one sentence, plain text, 129 characters,
# 24 words: an unpopular food opinion that could start an argument
# at any dinner table, and a concrete image everyone at the table
# has seen happen.
LINE = (
    "Ice cubes are just frozen tap water the restaurant sells you "
    "by the glass, and yours is already half empty before your "
    "first sip."
)

MAX_CHARS = 180


def validate(text):
    """Mirror the sealed gate: UTF-8 text, 1 to 180 chars, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d cap" % (len(text), MAX_CHARS)
        )
    if text.count("\n") > 0:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(LINE)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
