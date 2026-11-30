#!/usr/bin/env python3
"""One Word Monday — write the single word that sums up Monday.

The word: Reboot. The weekend powers the week down; Monday switches
it back on. No punctuation, no explanation — the word does the work.
"""

import os

WORD = "Reboot"
MAX_CHARS = 16


def main():
    word = WORD.strip()
    if not word or len(word) > MAX_CHARS or any(c.isspace() for c in word):
        raise SystemExit("entry must be one word of 1-16 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
