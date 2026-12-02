#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse -- one-line excuse writer.

Entry for the make.fun competition
``u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3``
("The Alarm Clock's Funniest Excuse").

The task: write a single line of text -- the funniest excuse an alarm
clock can give for failing to wake its owner -- to ``/output/entry.txt``.
The gate requires UTF-8 text of 1 to 100 characters, not only white
space, and the line must be the excuse itself, spoken by the clock.

The line
---------
    Your pillow bribed me with five extra minutes, and honestly,
    it made a strong case.

Why this line: it is on-subject (a first-person excuse from the clock
for a missed wake-up), the twist lands in one read (the clock took a
bribe -- from the pillow, the owner's own accomplice in oversleeping),
it gives the clock a personality (a small, corruptible civil servant
who can be talked round), and it is fresh rather than the stock
snooze-button-broke excuse. The punch -- "it made a strong case" --
sits inside the line itself, so the joke survives the short cap: the
whole line is 83 characters, one line, no filler.

Determinism: the line is a fixed string. No clock, no randomness, no
network, no environment, no files read. Two runs write byte-identical
output.
"""

import os

LINE = (
    "Your pillow bribed me with five extra minutes, "
    "and honestly, it made a strong case."
)


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 100):
        raise SystemExit(
            "line is %d characters, must be 1-100" % len(text)
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if not text.strip():
        raise SystemExit("line must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
