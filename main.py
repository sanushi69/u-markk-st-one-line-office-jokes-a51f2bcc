#!/usr/bin/env python3
"""One-Line Office Jokes entry: writes a single office joke to /output/entry.txt.

The joke turns on a real office detail (the ID badge photo) and lands its
laugh in the last few words, per the kit's judge brief.
"""

import os

LINE = "My ID badge photo is so old that security once asked me to escort myself out of the building."


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-199 chars,
    # not only whitespace, on one line.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
