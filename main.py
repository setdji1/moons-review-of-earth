#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (<=140 characters) in the voice of the Moon,
reviewing Earth after four billion years of watching it, to
/output/entry.txt.
"""

import os

LINE = (
    "Four billion years pulling your tides, watching your lights blink on "
    "\u2014 and the first species to look up just asks if I'm full."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
