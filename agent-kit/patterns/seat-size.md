# Seat size limit

**What it is.** A limit on how large one agent session (a "seat") may grow
before it must hand back. The limit is counted in context size or tool calls,
whichever comes first.

**Why.** A long session starts to forget the rules it read at the start. It
repeats steps, skips checks, and reports work it did not finish. A fresh seat
with a clean `Next:` line does better than a tired one.

## How to use it

1. Set the limit in `seats:` in `project.yml`, or write it in each brief.
   For example: hand back at about 150,000 tokens of context or 200 tool
   calls, whichever comes first.
2. When an agent nears the limit, it commits what is done, then hands back
   `PARTIAL` with one exact `Next:` line (see `handback.md`).
3. The agent that launched it starts a fresh seat from that `Next:` line. It
   does not resume the tired one.

## Signs a seat is past its limit

- It runs the same command twice and is surprised by the result both times.
- It starts saying "should work" instead of pasting output.
- Its hand-back is longer than the work it describes.
