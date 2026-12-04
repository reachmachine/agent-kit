# The hand-back

**What it is.** The one fixed message an agent sends when it stops. Nobody
reads its scratch work; this is its whole output.

**Why.** A free-text "done" hides what was not done. A fixed shape makes the
gaps visible, and lets the next agent pick up where this one stopped.

## The shape

```
Status: DONE | PARTIAL | BLOCKED
Ticket: PROJ-123 -- what the ticket does, in a few words
Review handoff: base=<full commit id> head=<full commit id>
Ran: <each command and what it printed, one line each>
NOT RUN: <each step you could not run, and why>
Next: <the one next step> | owner: <role> | by: <time>
```

- **DONE** means every success line in the spec passed, with evidence.
- **PARTIAL** means you stopped early, usually at the seat size limit. Say the
  last state in one line. The `Next:` line must be exact enough for a fresh
  agent to resume without asking you.
- **BLOCKED** means something outside your control stopped you: a missing
  access, a wrong spec, a refused action. Name it. Do not work around it.
- The `Review handoff:` line gives the reviewer exact commit ids. The reviewer
  checks both ids exist before reading anything else.
- Save the hand-back to the file your brief names, if it names one.

## Example

```
Status: PARTIAL
Ticket: PROJ-42 -- refunds are sent only once
Review handoff: base=none head=none (not committed yet)
Ran: pytest tests/billing -q -> 12 passed
NOT RUN: the end-to-end refund test, no test card configured
Next: write the duplicate-refund test, then commit | owner: executor | by: today 17:00
```
