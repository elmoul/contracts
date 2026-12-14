---
demandId: youtrack-20261214-contracts-plan-run-dependency-check
worker: contracts
date: 2026-12-14
status: blocked
shipped: ["v0.77.0 (local tag, not pushed)", "optional dependencyCheck on schemas/youtrack/planner.plan-run.json", "TypeScript + Python bindings updated", "CHANGELOG v0.77.0", "tests/validate_plan_run_dependency_check.py"]
---

# Fulfillment - `dependencyCheck` on `planner.plan-run`

The capability was not shipped before (no `dependencyCheck` anywhere in the repo at v0.76.0).

## What was built (local commit on main, local tag `v0.77.0`)

- `planner.plan-run.json` gains optional `dependencyCheck` (not in `required`; `additionalProperties` stays false on the run and on the new object): `{state: pending|ok|proposed|applied|waiting-owner|failed, proposalId? string, at date-time, detail string}`. Absent means not confirmed yet or predates the field.
- Bindings: `gen/ts/planner-plan-run.ts` and `dist/*.d.ts` (`dependencyCheck?`), Python `planner_plan_run.py` (`DependencyCheck`, `State`). Hand-applied equivalents of regeneration. No Java binding for youtrack; Java version still bumped. Versions 0.77.0 in all three files; CHANGELOG entry added.
- Pinned worktree `../contracts-worktrees/v0.77.0` created.

## Evidence

- `python tests/run_all.py`: all validators passed, including the new `validate_plan_run_dependency_check.py` (absent valid, six states valid, proposalId valid, bad state / missing at / missing detail / extra key / non-string proposalId rejected). `npx tsc --noEmit` in `gen/ts` clean. Python import of `DependencyCheck` works. Java binding unchanged (no youtrack schema), mvn not run.

## Blocked / remaining (owner)

Per D149 nothing was pushed. Remaining: `git push origin main v0.77.0`; the D031 clean-install acceptance from the pushed tag (Python, npm) cannot run until then; then the D043 origin demand to `youtrack` ("re-pin v0.77.0 and adopt"). Additive release: no consumer demands. Note `v0.76.0` is also still local-only.
