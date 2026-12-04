# Changelog

## 2026-12-04

Added:
- `agent-kit/agents/tester.md`: an independent tester. No proof, no done.
- `agent-kit/agents/helper.md`: a slim helper for one small job.
- `agent-kit/patterns/`: one-page patterns (`rule3-mutation.md`,
  `pick-tests.md`, `review-verdict.md`, `design-gate.md`, `brief-lint.md`,
  `handback.md`, `seat-size.md`, `work-queue.md`, `isolated-test-runs.md`)
  and an index, `README.md`.
- `agent-kit/patterns/leadership/`: an optional leadership layer as docs
  (`README.md`, `ceo.md`, `coo.md`, `cto.md`, `vp.md`).
- `project.example.yml`: `design.dir`, `seats.max_context_tokens`,
  `seats.max_tool_calls` and `quality.retro_cadence`, all null by default.

Changed:
- The architect, executor, reviewer and retro roles: design gate, fixed
  hand-back with `PARTIAL` and `Next:`, the review verdict block, and wider
  retro inputs. The retro cadence stays weekly by default and is configurable.
- `charter-core.md`: six roles, "no proof, no done", isolated test runs, the
  hand-back shape and the seat size limit. Still inside 150 lines.

No existing file names were removed.
