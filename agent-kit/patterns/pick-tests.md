# Pick the tests for a change

**What it is.** A rule, or a small script, that turns the list of changed
files into the list of test folders to run. It saves time and still covers
what changed.

**Why.** Running the whole suite on every change is slow, so people skip it.
Running only the test file next to the change misses its callers. A written
rule sits between the two and is the same for everyone.

## How to do it

1. List the changed files: `git diff --name-only <base>...<head>`.
2. Map each changed source folder to its test folder. Keep the map in one
   place in your project, not in people's heads.
3. Always add a short set of **guard tests**: tests that protect the whole
   repository, such as config loading or import checks.
4. Some files affect everything: shared test setup, global config, the
   dependency list. If one of those changed, print `WHOLE TREE` and run the
   full suite once.
5. Ignore docs-only changes, but say that you did.
6. Print the folders, one per line, so the output can feed the test command.

## Limits

- A map can go stale. When a bug slips through because a folder was not
  picked, fix the map in the same change.
- Run the picked tests on your change merged with the current deploy branch,
  not on your branch alone. Other work may have moved under you.
