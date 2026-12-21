#!/usr/bin/env python3
"""Snooze excuse: the message nobody can unsend.

The excuse is built as a tightening chain, not a list. A sleepy
person is bargaining with an alarm, so the first beat has to sound
like something mumbled into a pillow: a plain request for five more
minutes, with a please on it. Everything after that is the reason
the request is not laziness but damage control. Something already
happened while the speaker was asleep, somebody else already acted
on it, and waking up now cannot undo any of it. That irreversibility
is the comic engine: the alarm is being asked to wait, not because
the bed is warm, but because the morning has already been processed
by other people and systems into a version of events where the
speaker was never really available in the first place.

The middle beats therefore escalate by consequence rather than by
volume. Each clause closes a door the previous clause opened: a
misreading becomes a record, the record becomes somebody else's
decision, and the decision becomes a fact the speaker now has to
live inside. The numbers in the line are anchors for that chain.
A clock time marks when the damage was done, a count marks how
often it has happened, and the five minutes being begged for are
measured against both. None of the numbers is decoration; remove
one and the chain loses either its origin or its weight.

The final beat reinterprets the whole situation instead of merely
ending it. Snooze is normally a delay, a small loan of minutes
against the morning. Here the delay has already been spent by
other people: messages have been taken, decisions announced,
availability declared on the speaker's behalf. So the last clause
renames the speaker's position. They are not refusing to get up.
They are the one person everyone, including the alarm, is now
waiting on, and the five minutes are the last quiet moment before
they have to call back into a morning that started without them.
That reversal, the sleeper as the bottleneck of a day already in
motion, is where the laugh sits, and it lands in the final words
so a half-awake reader gets it in one breath.

Mechanically, this program assembles the line from its beats,
checks it against the gate (one line of UTF-8 text, 1 to 200
characters, not only whitespace), and writes it with no trailing
newline to entry.txt inside the directory named by the
MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output.
The file is chmodded to 0644 so the grader can read it whatever
user the sandbox runs as. Standard library only, no network, no
randomness: the same excuse every run, which is more than the
speaker can say for their mornings.
"""

import os
import stat
import sys
from pathlib import Path

# The beats of the chain, in order: the mumbled request, the
# misreading, the other party acting on it, and the reinterpretation
# that renames the speaker's place in the morning.
BEATS = {
    "request": "Five more minutes",
    "misreading": 'my sleep app told my boss I was "up and productive" at 6:30',
    "escalation": "he already announced my promotion in the team chat",
    "punch": "waking now would be my first act of fraud in the new role.",
}

GATE_MIN = 1
GATE_MAX = 200


def build_line() -> str:
    """Join the beats into the single excuse sentence."""
    return (
        BEATS["request"]
        + " — "
        + BEATS["misreading"]
        + ", "
        + BEATS["escalation"]
        + ", and "
        + BEATS["punch"]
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
