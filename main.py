"""Funniest Error Message for Real Life Wins.

Writes a single original one-sentence error message about an
everyday human problem, complete with a realistic error code,
to ``entry.txt`` in the output directory.

Output directory: ``$MAKEFUN_OUTPUT_DIR`` when set (falling back to
``$MAKEFUN_OUTPUT``), otherwise ``/output`` (the grader's output
directory).

The message is a fixed string, so every run produces byte-identical
output. Before writing, the program validates the message against
the competition gate and the task rules:

* 1 to 180 characters (gate in RULES.txt)
* exactly one sentence, plain text, no newline or carriage return
* at most 25 words
* not only whitespace
"""

import os
import sys

# SPDX-License-Identifier: MIT

ENTRY = (
    "ERR_SNOOZE_OVERFLOW: You pressed snooze 14 times, so your alarm "
    "has quietly resigned and left a farewell note on the nightstand."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text):
    """Check the entry against the gate and the task rules."""
    if not text or not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, over the 180-character gate" % len(text)
    if text != text.strip():
        return "entry has leading or trailing whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    words = text.split()
    if len(words) > MAX_WORDS:
        return "entry is %d words, over the 25-word limit" % len(words)
    if text.count(".") != 1 or not text.endswith("."):
        return "entry must be exactly one sentence ending in a full stop"
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print("wrote %s (%d characters, %d words)" % (path, len(ENTRY), len(ENTRY.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
