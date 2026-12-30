---
demandId: conventions-20261230-contracts-ai-test-of-a-model
worker: contracts
date: 2026-12-30
status: done
shipped:
  - "795537d contracts v0.108.0: shapes for a test of one provider and one model"
  - "version 0.108.0 in the Java, TypeScript and Python packages, ready to tag (not tagged, not pushed)"
---

# Report: shapes for a test of one provider and one model

None of it was there before this session.

## What shipped

`agent-runner/ai.test-request` and `agent-runner/ai.test`, both closed, with Java, TypeScript and Python bindings. No existing schema changed.

Where the criteria left a choice, this is what was built:

- Every key of both shapes is required. What is not known is `null`, `effort` in the request included.
- `id`, `runtime`, `model`, `effort` and `modelUsed` cannot be empty.
- `durationMs`, `tokensIn` and `tokensOut` are whole numbers, 0 or more.
- The schema holds that `answer` is set only when `answered`, and `error` and `reason` only when `failed`.
- The other direction is not required: an `answered` test may have `answer` null, and a `failed` one may have `error` or `reason` null. `answerCut` and `endedAt` are not tied to `state`.

## Evidence

- `python tests/run_all.py`: passed. `tests/fixtures/ai-test/` has 66 examples: valid ones for each state and for the request, and invalid ones for the rules, each refused for its own reason.
- `bindings.py check`: 0 differ. `mvn clean test`: 79 tests, 0 failures. `tsc --noEmit`: passed.
- Python here has no `date-time` checker for `jsonschema`, so the bad-time examples were checked against the Python binding only.

## For the next demands

- **The generated types do not hold the state rules.** Check them in code or validate against the schema.
- **Java:** `io.platform.contracts.agentrunner.AiTest` and `AiTestRequest`. A null is written as `null`. Jackson needs `JavaTimeModule` with `WRITE_DATES_AS_TIMESTAMPS` off.
- **Secrets:** "never logged, never stored" is in the descriptions only. The Java `toString()` prints `message` and `answer`, so do not log the objects whole.

## Not done, for after the owner pushes

- The tag `v0.108.0`, its push and the worktree `git worktree add --detach ../contracts-worktrees/v0.108.0 v0.108.0`. `v0.107.0` is the version below it and goes first.
- The install test from the pushed tag (D031).
- No re-pin demand was raised to the origin; it needs the tag on origin first.
