# Patterns

These pages describe checks and working habits **as patterns**. The kit does
not ship a script for them yet. Each page says what the check does, why it
exists, and how to do it by hand or build it for your own project.

When a role file points here, follow the page by hand, or use your own script
that does the same thing. If you build one, the kit's rule still applies: break
it on purpose and show its test go red before you trust it.

| Page | One line |
|---|---|
| `rule3-mutation.md` | Prove a new test can fail by running it with the code change removed. |
| `pick-tests.md` | Choose which tests to run from the files a change touched. |
| `review-verdict.md` | A fixed block at the end of every review that a merge check can read. |
| `design-gate.md` | A reviewed design must exist before risky code is written. |
| `brief-lint.md` | Check a brief for another agent before you send it. |
| `handback.md` | The fixed shape of every hand-back, including `PARTIAL` and `Next:`. |
| `seat-size.md` | Hand back before an agent session grows too large to follow its rules. |
| `work-queue.md` | One shared list of waiting work, so no agent sits idle or duplicates another. |
| `isolated-test-runs.md` | Run each agent's tests apart, so one run cannot break another. |
| `leadership/` | An optional layer of leader roles above the four core roles. |
