---
demandId: conventions-20261231-contracts-a-sentry-account-and-the-error-reports-command
worker: contracts
date: 2026-12-31
status: done
shipped:
  - "dc88a9a contracts v0.109.0: a Sentry account and the error-reports set-up command"
  - "version 0.109.0 in the Java, TypeScript and Python packages, ready to tag (not tagged, not pushed)"
---

# Report: a Sentry account and the error-reports command

None of it was there before this session.

## What shipped

- `launcher/provider-account`: kind `sentry` with a closed block `sentry` (`tokenFile`, `organization`, `region` required; `team` optional). A kind requires its own block and refuses the other three.
- `launcher/setup-receipt`: command `error-reports`, described as the demand says.
- `app.descriptor` `observe.errors.tokenRef`: description only. The shape is unchanged.

Where the criteria left a choice, this is what was built:

- `organization` and `team` follow the `vercel.team` slug pattern, at most 64 characters.
- On `error-reports` the only secret step target is `SENTRY_DSN`, and a step with that target must be `secret: true`, so it cannot carry `current` or `wanted`.
- The schema does not look for an address inside the free text of other steps or of `reason`. The producer scrubs those.

## Evidence

- `python tests/run_all.py`: passed. It includes valid `sentry` accounts with and without `team`, a valid `error-reports` plan and apply, and invalid examples for the new rules. Every earlier example is unchanged and passes.
- The new examples were not run against the old schemas to see them fail.
- `bindings.py check`: 0 differ. `mvn clean test`: 79 tests, 0 failures. `tsc --noEmit`: passed.
- The first `bindings.py generate` stopped because Windows Application Control blocked a `black` DLL. A rerun worked.

## For the next demands

- **The generated types do not hold the conditional rules.** Check them in code or validate against the schema.
- A reader that matches `kind` or `command` exhaustively needs the new value before a producer sends it.
- `gen/ts/package-lock.json` still says 0.21.0. It was left alone.

## Not done, for after the owner pushes

- The tag `v0.109.0`, its push and the worktree `git worktree add --detach ../contracts-worktrees/v0.109.0 v0.109.0`.
- The install test from the pushed tag (D031).
- No re-pin demand was raised to the origin; it needs the tag on origin first.
