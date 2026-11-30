#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes a single original one-line programmer joke to /output/entry.txt.
The joke is one line, 79 characters, UTF-8, no trailing blank lines.
"""

import os

JOKE = "I pushed a one-line fix to production on Friday. The rollback is still running."


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Refuse to write a line that
    # would fail it, so a bad edit can never ship as the entry.
    assert 1 <= len(JOKE) <= 140 and JOKE.strip(), "joke breaks the 140-char gate"
    assert "\n" not in JOKE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
