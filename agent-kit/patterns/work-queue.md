# The work queue

**What it is.** One shared list of work that is ready to start, read by
whoever launches agents. Each item says what it needs before it can start.

**Why.** Without one list, two agents pick the same job, or a machine sits
idle while work waits in someone's notes. With one list, "what next?" has
one answer.

## How to keep it

1. Keep the list in your tracker, not in a private file. One item per ticket.
2. Each item carries:
   - **Ready or waiting.** Waiting items name what they wait for, such as
     another ticket or a human decision.
   - **Its rank.** One ranked order, set by one owner.
   - **Its size,** so it fits one seat (see `seat-size.md`).
3. Before starting a new agent, take the top ready item and **claim it** in the
   tracker with a comment that names the holder and the branch.
4. Never start a second agent on an item already claimed. If the first agent
   stopped, resume from its `Next:` line instead.
5. When there is free capacity and a ready item, start it. Do not wait for a
   quiet moment.

## A simple rule for "ready"

An item is ready when nothing it depends on is still open. Mark those links in
the tracker ("A blocks B"), so the rule is a query, not a judgement call.
