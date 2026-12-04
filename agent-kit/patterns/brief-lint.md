# Check a brief before you send it

**What it is.** A short checklist run on every brief one agent writes for
another, before the other agent starts.

**Why.** A new agent knows only what its brief says. A brief that misses its
limits or its output shape comes back with the wrong thing, and the whole
session is spent again.

## The checklist

A brief passes when it has all of these:

1. **Seven labelled parts:** role, task, context, input data, constraints, one
   short example, output format.
2. **Full paths.** Every file is named by its full path, never "the usual
   folder".
3. **The seat size limit** (see `seat-size.md`) and what to do when it is
   reached.
4. **Where the agent works:** its own worktree, or read-only.
5. **What it may not do:** for example push, deploy, spend money, or write
   outside its folder.
6. **The hand-back shape** (see `handback.md`), with the file it saves to.
7. **No conclusions to confirm.** A brief for a reviewer or tester gives the
   ticket and the evidence, never the author's opinion of the result.

## Doing it by script

Each line above is a simple text search: the seven part labels, a size limit
number, a hand-back line. A small script that fails a brief missing any of
them is easy to build. Test it on one good and one bad brief.
