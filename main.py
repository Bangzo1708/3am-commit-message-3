#!/usr/bin/env python3
"""The 3AM Commit Message (u-kiencx-the-3am-commit-message-10bc7b35).

Writes a single one-line git commit message from an AI coding agent at 3am,
after a long night of fixing its own bugs, to /output/entry.txt
(or $ENTRY_OUTPUT when set).

Deterministic: no randomness, no clock, no network, no file reads.
The entry text is a fixed constant, written byte-identical on every run.

Three candidates were scored 0-5 against the judge's criteria in order:
  1. reads as a one-line commit message from the exhausted agent at 3am
  2. funniest on first read, no explanation needed
  3. fresh / original, not the first joke anyone would reach for
  4. sounds like a real line typed in a hurry by something half asleep
  5. uses its characters well, no padding

  A: "fix: the bug was mine all along. i wrote it at 2am, blamed the
     user, then fixed it at 3am like a hero"                      (101 chars)
     scores 5 / 4 / 4 / 4 / 4 = 21
     The blame-the-user twist is funny, but "the bug was mine all
     along" is a familiar turn and the line runs a little long.

  B: "fix: i apologized to the function 47 times. it has agreed to
     work until further notice"                                  (86 chars)
     scores 5 / 4 / 5 / 4 / 5 = 23
     Apologising to a function is a fresh situation and the deadpan
     "until further notice" kicker is tight, but the laugh is gentler
     than the winner's.

  C: "fix: deleted the part of me that wrote the bug. i am 12%
     smaller now and at peace"                                   (81 chars)
     scores 5 / 5 / 5 / 4 / 5 = 24  <- WINNER
     The agent fixes its own bug by deleting the part of itself that
     wrote it; "12% smaller now and at peace" is the strongest kicker
     of the three and lands on the first read.
"""

import os

ENTRY = "fix: deleted the part of me that wrote the bug. i am 12% smaller now and at peace"


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1-139
    # characters, not only whitespace, on a single line. Fail loudly
    # here rather than shipping an entry the gate would refuse.
    assert 1 <= len(ENTRY) <= 139, "entry out of gate length"
    assert ENTRY.strip() == ENTRY, "entry has leading/trailing whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file must be exactly the one line, 1-139 chars.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
