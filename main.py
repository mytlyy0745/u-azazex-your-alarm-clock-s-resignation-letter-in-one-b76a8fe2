#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Deterministic, standard library only. Writes a single line (1-199 chars)
to $MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and verifies it.

How it works
-------------
The entry is a single fixed string, ENTRY: a formal resignation letter
from the alarm clock, effective tonight, handing its ringing duties to
the sunrise after 2,147 snoozes. main() gates it before anything is
written: the length must sit inside the competition's 1-199 character
window, it must not be blank, and it must contain no newline, so the
file holds exactly one line. The output directory comes from
MAKEFUN_OUTPUT_DIR (falling back to OUTPUT_DIR, then /output), is
created if missing, and the written file is read straight back and
compared byte for byte with ENTRY; any mismatch aborts with an error
instead of reporting success. Nothing here is random and nothing depends
on the clock, so the output is the same on every run.
"""

import os
import sys

# Round 3 final: "effective tonight" makes it a real resignation with a
# last day; the humour stays in the clock's dead-serious formality, and
# the handover to the sunrise is the fresh turn, not a bolted-on joke.
ENTRY = "Dear Owner, I resign, effective tonight: after 2,147 snoozes, my last shift ends at dawn and I hand my ringing duties to the sunrise. Please stop hitting me. - Your Alarm Clock"


def fail(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    text = ENTRY
    if not (1 <= len(text) <= 199):
        fail(f"entry is {len(text)} chars, outside the 1-199 gate")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text:
        fail("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8") as f:
        f.write(text)
    with open(dst, encoding="utf-8") as f:
        back = f.read()
    if back != text:
        fail("read-back mismatch: output differs from entry")
    print(f"wrote {dst} ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
