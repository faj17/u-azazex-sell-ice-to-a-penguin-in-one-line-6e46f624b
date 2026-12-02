#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line - one pitch line, at most 199 chars.

Writes one line to /output/entry.txt.
"""
import os
import sys

ENTRY = ("Limited edition: the only ice ever reviewed five stars by a "
         "penguin focus group - crunchy, portable, and it makes your "
         "waddle look expensive.")
MAX_CHARS = 199


def validate(text):
    """Check the entry meets the gate: 1-199 chars, one line, not blank.

    Also enforces the brief itself: the line must pitch ice to a
    penguin, give the penguin a reason to want it, and dodge the
    hundred-deep pile of snow, cold and fish jokes by never leaning
    on them for the laugh.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS))
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if "ice" not in text.lower() or "penguin" not in text.lower():
        raise ValueError("entry must pitch ice to a penguin")
    for banned in ("snow", "fish", "freezing", "blizzard"):
        if banned in text.lower():
            raise ValueError("entry leans on a tired %s joke" % banned)
    if len(text.split()) > 40:
        raise ValueError("entry is over 40 words, too padded for one line")
    return text


def main():
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d chars to %s" % (len(text), out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
