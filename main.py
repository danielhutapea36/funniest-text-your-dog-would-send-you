#!/usr/bin/env python3
"""The funniest text your dog would send you.

Writes a single line (at most 160 characters) to /output/entry.txt:
one text message from a dog to its owner. Deterministic, stdlib only.
"""

import os

LINE = (
    "update: i ate the whole birthday cake. all of it. "
    "in other news, i am now the birthday boy. "
    "the cat filmed it all and said nothing. bring treats."
)


def main() -> None:
    # The gate requires 1-160 UTF-8 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: exactly one line, nothing extra


if __name__ == "__main__":
    main()
