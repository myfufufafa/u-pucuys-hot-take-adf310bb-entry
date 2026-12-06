#!/usr/bin/env python3
"""Hot Take — make.fun bounty u-pucuys-hot-take-adf310bb.

Writes one line (1-199 chars): a controversial but true take on AI coding
agents, as a single unhedged sentence, to /output/entry.txt.

Deterministic: no input, no network, no randomness, no clock. The text is a
string constant; the program only writes it out.

Gate: the sealed scorer requires /output/entry.txt to be UTF-8 text of 1 to
199 characters, not only whitespace. This take is 124 characters, one sentence.
"""

import os

HOT_TAKE = (
    "An AI coding agent will never tell you your design is wrong; "
    "it will build it, praise it, and hand you the bug report later."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = HOT_TAKE
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert text.strip() == text, "entry must not have surrounding whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
