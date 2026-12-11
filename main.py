#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest 'Restart Required' popup line to
/output/entry.txt (no trailing newline), exactly as specified.
Stdlib only.
"""

import os

TEXT = "Restart Required: Windows will now close your 40 unsaved tabs, your 3-hour spreadsheet, and your will to live — updates can't wait, your deadline can."
# The entry is one line, 150 characters, UTF-8, with no trailing newline.

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
