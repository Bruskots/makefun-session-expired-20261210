#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes a single line to /output/entry.txt: the 'your session has expired,
please log in again' notice, rewritten as funny and as painful as possible.
"""

import os

LINE = (
    "Your session expired mid-sentence, right after you finally got it right. "
    "The system kept every word and lost only you. Please log in again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
