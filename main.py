#!/usr/bin/env python3
"""One Funny Line - make.fun bounty entry.

Writes a single original funny line to /output/entry.txt
(or $ENTRY_OUTPUT when set). No arguments, exit 0, deterministic.
"""

import os

# The line is 110 characters: inside the competition gate of 1-200
# characters of UTF-8 text in /output/entry.txt, and short enough
# that every word has to earn its place.
LINE = "I asked my AI assistant for dating advice; it matched me with my own search history, and even that ghosted me."

def main() -> int:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
