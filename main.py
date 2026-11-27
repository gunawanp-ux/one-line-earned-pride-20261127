#!/usr/bin/env python3
"""One Line of Earned Pride — make.fun entry.

Writes a single line of text (1-240 characters) to /output/entry.txt:
a quiet, earned moment of pride for someone in a scene.
"""

import os

ENTRY = (
    "After eleven years of night shifts, Mara listened while her daughter "
    "read the bedtime story aloud \u2014 and didn't correct a single word."
)


def main() -> None:
    # Gate: the entry must be 1-240 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 240, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
