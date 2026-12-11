#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying at 1% battery.

Entry for make.fun bounty u-tidy-panda-32-the-funniest-one-line-thing-your-9006c658.
Writes exactly one line (1-120 characters) to /output/entry.txt.
"""

import os

LINE = "Tell my tabs I loved them. All 47 of them. Equally."


def main() -> None:
    # Gate self-check: one line, 1-120 characters, not only whitespace.
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
