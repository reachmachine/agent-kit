# Isolated test runs

**What it is.** Each agent runs its tests against its own copy of anything the
tests share: its own worktree, its own test database, its own ports and temp
folders.

**Why.** When several agents run tests at once against one shared test
database, one run wipes another's data, and tests fail for reasons that have
nothing to do with the change. People then re-run until green, and real
failures get lost in the noise.

## How to do it

1. **Own worktree.** Each agent works and tests in its own git worktree.
2. **Own test services.** Start a private test database (or other service) per
   agent, with a name and port unique to that agent, and remove it after.
3. **Own temp folder.** Point temp files at a folder inside the agent's own
   scratch space.
4. **Fixed worker count.** Run tests in parallel with a small fixed number of
   workers, not "as many as the machine has". Too many workers can run the
   machine out of memory, and every run fails at once.
5. **Wait for a slot.** If the machine can only take a few test runs at a time,
   make agents queue for a slot rather than all start together.

## Flaky tests

A test that passes alone but fails when run beside others is **flaky**. Name
it in writing the same day and fix or quarantine it. Never "re-run until
green": that hides the next real failure behind it.
