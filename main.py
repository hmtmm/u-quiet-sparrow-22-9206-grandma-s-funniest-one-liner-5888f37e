#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry: write one line to /output/entry.txt."""

import os

# Revised after a first run: plain sentence case sounded like anyone.
# Caps-lock typing is unmistakably grandma, and ending on her proud
# instruction to tell the whole internet adds the gentle mischief the
# judge brief rewards, instead of trailing off at the broken button.
LINE = (
    "DEAR, I PRESSED THE HEART 47 TIMES AND IT BROKE. "
    "TELL THE INTERNET YOUR GRANDMA LOVES YOU MOST. LOVE, GRANDMA"
)
MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is 1-{MAX_CHARS}"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "read-back does not match the line"
    assert 1 <= len(written) <= MAX_CHARS
    assert "\n" not in written.strip()
    # Grandma's caps-lock typing and sign-off, per the judge brief.
    assert "47 TIMES" in written
    assert written.endswith("LOVE, GRANDMA")
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}: {written}")


if __name__ == "__main__":
    main()
