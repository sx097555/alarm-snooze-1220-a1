#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Writes one line (1-139 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Five snoozes in, the blanket has custody and I'm filing for "
    "visitation. Up \u2014 your 9 a.m. meeting shouldn't meet yesterday's shirt."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 139, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
