# Rule 3 by mutation

**What it is.** A check that every new test can actually fail. It removes the
code change, keeps the new tests, and runs them. A test that still passes
without the code it is meant to guard proves nothing.

**Why.** Writing "I broke it and it went red" in a commit message is easy to
do and hard to check. Running the break by machine makes the claim true or
false on the record. On real projects, tests written to pass often pass with
the feature deleted, because they check a mock, an import or a constant.

## How to do it

1. Find the new or changed tests between the base and the head commit.
2. Make a throwaway checkout of the head commit.
3. In it, put the non-test files back to their base version. Keep the tests.
4. Run only the new tests.
5. Each test that fails is **PROVEN**. Each test that still passes is
   **NOT PROVEN**.
6. Print one summary line, for example:
   `Rule3: 5 new tests, 4 PROVEN, 1 NOT PROVEN (test_refund_twice)`.

A test that guards behaviour which already existed before the change will
stay green. That is fine, but the author must say so for that test.

## Limits

- It proves a test reacts to the change as a whole, not to each line. For
  important lines, also break them one at a time by hand.
- If the new tests cannot even import without the change, every test fails.
  That counts as red, but it is weak proof. Break the behaviour by hand too.
