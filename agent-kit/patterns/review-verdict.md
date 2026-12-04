# The review verdict block

**What it is.** Every review ends with the same fixed block. A merge check reads
the block and refuses the merge if anything is missing or wrong.

**Why.** A review written as free text can be read in more than one way, and a
merge decided by reading free text can merge the wrong commit. A fixed block
names the exact commit that was reviewed and the verdict, so a later commit
cannot slip through on an old pass.

## The block

```
<!-- REVIEWER-VERDICT:START -->
Verdict: PASS
Ticket: PROJ-123
Base: <full base commit id>
Head: <full head commit id>
Rule3: <the mutation run's summary line, or CANNOT SEE -- why>
Tests run: <each command and its count, one line>
<!-- REVIEWER-VERDICT:END -->
```

Nothing goes below the block.

## What a merge check does with it

1. Find the block. No block, no merge.
2. Every line is present and not empty.
3. `Verdict:` is exactly `PASS`.
4. `Head:` is a real commit, and it is the commit being merged. A newer commit
   on the branch needs a new review.
5. `Ticket:` matches the ticket named in the commit.

## Limits

- The block proves a review happened on that commit. It does not prove the
  review was good. Spot-check reviews against later bugs (the retro role does).
