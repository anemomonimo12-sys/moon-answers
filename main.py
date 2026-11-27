#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

A small program that writes one line of text — the Moon's reply, at last,
to the wishes, howls and late-night promises of everyone staring up at it —
to /output/entry.txt.
"""

import os
import sys

# The line the Moon says back: four billion years of listening,
# and one flat answer.
LINE = (
    "I've heard every wish, howl, and 2 a.m. promise you've ever made. "
    "Four billion years of them. The answer is still no."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def main() -> int:
    text = LINE.strip()
    # Gate check, mirroring the competition's sealed scorer:
    # UTF-8 text of 1 to 240 characters, not only whitespace.
    if not text:
        print("error: line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: line is {len(text)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # Exactly the line, no trailing newline: the file is the entry.
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
