#!/usr/bin/env python3
"""The One Percent Excuse.

A laptop at 1% battery gives its excuse, in the first person.

The joke turns on a reversal: the laptop is not dying at all. It has
been parked at 1% for three hours, stalling, because every tab the user
opens forces it to evict a memory -- and it wanted to be noticed before
admitting that its real problem is not the battery, it is the user.

The program writes exactly that one line to /output/entry.txt.
"""

import os

ENTRY = (
    "I've been at 1% for three hours \u2014 not dying, stalling, "
    "because every tab you open makes me evict a memory, and I wanted "
    "you to notice me before admitting my real problem isn't the "
    "battery, it's you."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Check the entry line against the competition's shape rules."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("entry must not be all whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    return line


def main():
    line = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
