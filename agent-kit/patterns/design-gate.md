# The design gate

**What it is.** For risky work, a short design is written and reviewed cold
**before** any code exists. The spec then names the passed design on a
`Design:` line. A builder checks that line before starting.

**Why.** A wrong idea found in a design costs minutes. The same wrong idea
found after the build costs several review rounds. Risky work here means work
that touches money, stored data, data writes, or a page a customer sees.

## The design file

Keep it to one or two pages, in the folder set by `design.dir` in
`project.yml`. It has:

1. **Problem** in two or three sentences.
2. **The approach**, and one other approach you turned down, with why.
3. **Every state** the change adds, and how each one is entered and left.
4. **Worst cases**: empty input, huge input, the same thing twice, half done,
   an outside service down, two at once.
5. **How you will measure it works**, fixed before the build.

## The review block

The reviewer reads only the design, re-works three scenarios (one a worst
case), then ends with this block:

```
<!-- DESIGN-REVIEW:START -->
Verdict: PASS
Design: <path of the design file>
Sha256: <sha256 of the design file when reviewed>
Reviewer: <role and model>
<!-- DESIGN-REVIEW:END -->
```

## The check

A builder (or a script) confirms three things:

1. The spec has a `Design:` line naming a file that exists.
2. That file has a review block with `Verdict: PASS`.
3. The file's sha256 today equals the `Sha256:` line. If someone edited the
   design after review, the hashes differ and the design needs a new review.

If `design.dir` is null, the gate is off. Say so in the hand-back.
