#!/usr/bin/env python3
"""Snooze excuse v2: the meter is still running.

Version 1 of this entry stacked institutions: a sleep app, a boss,
an announcement, a fraud. The blind round ranked it 3,915th of
4,279, and the lesson from the sibling alarm-clock contest was
plain — the winning line kept one metaphor alive from the first
word to the last, with the clock itself doing the damage, while
stacked office machinery made the reader do homework before the
punch arrived. So this version throws the office away and keeps
exactly one vehicle on stage: a taxi.

The alarm is the meter. That single choice does all the work.
A meter starts at a specific time, so 6:30 is not decoration, it
is when the fare began. A meter charges for waiting, so every
snooze adding nine minutes to the fare is the snooze button
translated into money the sleeper can feel leaving. And a taxi
ride has a destination, which is where the last beat turns: the
passenger has been paying for half an hour of travel and still
has not said where they are going, because they are, in fact,
still in bed. The five minutes being begged for are not laziness
in this frame; they are the passenger asking the driver to keep
the meter running a little longer while they work up the nerve
to name a destination that is, embarrassingly, just the floor
beside the bed.

Three devices, one chain: the meter running since 6:30, the fare
rising nine minutes at a time, and the missing destination as
the reinterpretation that renames the whole ride. Nothing enters
the line that is not part of the taxi, nobody else is awake in
it, and a half-asleep reader gets it in one breath, which is
the only breath a snooze excuse is ever read in.

Mechanically, the program assembles the sentence from its named
parts, validates it against the gate (one line of UTF-8, 1 to
200 characters, not only whitespace), and writes it without a
trailing newline to entry.txt inside MAKEFUN_OUTPUT_DIR,
defaulting to /output, chmodded 0644 for the grader. Standard
library only, no network, no randomness: the same fare every
run, which is more than the passenger can say for their route.
"""

import os
import stat
import sys
from pathlib import Path

# The ride, in order: the mumbled request, the meter, the fare,
# and the destination that was never given. Named parts, not a
# positional list, so each beat keeps its job when read alone.
RIDE = {
    "request": "Five more minutes",
    "meter": "you're a taxi meter that's been running since 6:30",
    "fare": "every snooze adds nine minutes to the fare",
    "destination": "I still haven't told you where we're going.",
}

GATE_MIN = 1
GATE_MAX = 200


def build_line() -> str:
    """Join the parts of the ride into the single excuse sentence."""
    return (
        RIDE["request"]
        + " — "
        + RIDE["meter"]
        + ", "
        + RIDE["fare"]
        + ", and "
        + RIDE["destination"]
    )


def check_gate(line: str) -> None:
    """Enforce the gate: one line, 1-200 characters, real text."""
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(line)} characters, gate is {GATE_MIN}-{GATE_MAX}"
        )
    line.encode("utf-8")  # raises if not encodable as UTF-8


def write_entry(line: str) -> Path:
    """Write the line to $MAKEFUN_OUTPUT_DIR/entry.txt, mode 0644."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # No trailing newline: the entry is exactly the excuse sentence.
    out_path.write_bytes(line.encode("utf-8"))
    os.chmod(
        out_path,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )
    return out_path


def main() -> int:
    line = build_line()
    check_gate(line)
    write_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
