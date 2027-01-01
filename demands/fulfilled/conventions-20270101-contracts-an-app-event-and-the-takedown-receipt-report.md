---
demandId: conventions-20270101-contracts-an-app-event-and-the-takedown-receipt
worker: contracts
date: 2027-01-01
status: done
shipped:
  - "4fb0535 contracts v0.110.0: work.changed kind app and the production-takedown setup command"
  - "version 0.110.0 in the Java, TypeScript and Python packages, ready to tag (not tagged, not pushed)"
---

# Report: an app event and the takedown receipt

None of it was there before this session.

## What shipped

- `state.event` `work.changed`: `kind` takes `app`. The descriptions of `kind`, `id` and the payload say so.
- `launcher/setup-receipt`: command `production-takedown`, described as the demand says.
- On that command a secret step's `result` is `would-remove` on a plan and `removed` on an apply. The other commands stay `set` or `kept`.

## Evidence

- `python tests/run_all.py`: passed. It includes the three `app` events, a takedown plan, finished apply, apply with owner steps and failed apply, and an invalid example for each new rule.
- The four new valid receipts and three events are refused by the previous schemas. The Java test also failed on `app` before the Java class was regenerated.
- No earlier example changed, and all pass.
- `bindings.py check`: 0 differ. `mvn clean test`: 79 tests, 0 failures. `tsc --noEmit`: passed.
- The `verify` workflow itself runs on push, so it has not run.

## For the next demands

- **The generated types do not hold the conditional rules.** Check them in code or validate against the schema.
- A reader that matches `kind` or `command` exhaustively needs the new value before a producer sends it.

## Not done, for after the architect pushes

- The tag `v0.110.0`, its push and the worktree `git worktree add --detach ../contracts-worktrees/v0.110.0 v0.110.0`.
- The install test from the pushed tag (D031).
- No re-pin demand was raised to the origin; it needs the tag on origin first.
