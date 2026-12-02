#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes one line to /output/entry.txt: the excuse an alarm clock gives
for failing to wake its owner, spoken by the clock itself, in the
first person. Python 3 standard library only, deterministic, no network.
"""

import os

# The excuse, in the clock's own voice. Three beats: the ring, the
# snooze, the resignation -- a clock that has had enough of mornings.
EXCUSE = "I rang, you snoozed, I unionized. Effective immediately, I don't do mornings."


def main():
    line = EXCUSE.strip()
    # Enforce the gate from RULES.txt: /output/entry.txt must be UTF-8
    # text of 1 to 100 characters, not only white space, a single line.
    if not line or len(line) > 100:
        raise SystemExit(
            "excuse must be 1-100 characters, got %d" % len(line)
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
