---
demandId: conventions-20261230-contracts-ai-connection
worker: contracts
date: 2026-12-30
status: done
shipped:
  - "37247a7 contracts v0.107.0: shapes for an AI provider connection and a sign-in in progress"
  - "version 0.107.0 in the Java, TypeScript and Python packages, ready to tag (not tagged, not pushed)"
---

# Report: shapes for an AI provider connection and a sign-in

None of it was there before this session.

## What shipped

`agent-runner/ai.connection`, `ai.sign-in`, `ai.sign-in-request` and `ai.sign-in-code`, all closed, with Java, TypeScript and Python bindings. No existing schema changed.

Where the criteria left a choice, this is what was built:

- Every key of `ai.connection` and `ai.sign-in` is required. What is not known is `null`.
- Only the fields you marked "or null" can be null. So inside `usage`, all four values are required and not null: a runtime that does not know one of them (for example `resetsAt`) sends `usage: null`.
- `usedPercent` is 0 or more, with no upper limit. `windowMinutes` is a whole number, 1 or more.
- `runtime`, `program.name`, a model's `id`, `label` and each effort, and a sign-in's `id` cannot be empty.
- `models`, `efforts` and `signInWays` may be empty lists.
- No rule ties `state` to another field (for example `signed-out` does not require a `reason`).

## Evidence

- `python tests/run_all.py`: passed. Examples in `tests/fixtures/ai-connection/`: 15 valid, one for each state of both shapes among them, and 98 invalid, each refused for its own rule.
- `bindings.py check`: 0 differ. `mvn clean test`: 78 tests, 0 failures. `mvn package`: exit 0. `tsc --noEmit`: passed.
- The new Java test fails without the setting that writes nulls, and passes with it.
- Python here has no `date-time` checker for `jsonschema`, so the bad-time examples were checked against the Python binding only.

## For the next demands

- **Java:** classes are in `io.platform.contracts.agentrunner`. A null is written as `null`. Jackson needs `JavaTimeModule` with `WRITE_DATES_AS_TIMESTAMPS` off. The classes are not a validator: check against the schema where the limits matter.
- **TypeScript:** the exported type `AiUsage` includes `null` (it is the type of the `usage` field).
- **Secrets:** "never logged, never stored" for `url`, `userCode` and `code` is in the descriptions only. agent-runner and the console have to keep it, and the generated `toString()` of the Java classes prints these fields, so the objects must not be logged whole.

## Not done, for after the owner tags and pushes

- The tag `v0.107.0`, its push and the worktree `git worktree add --detach ../contracts-worktrees/v0.107.0 v0.107.0`.
- The install test from the pushed tag (D031).
- No re-pin demand was raised to the origin; it needs the tag on origin first.
