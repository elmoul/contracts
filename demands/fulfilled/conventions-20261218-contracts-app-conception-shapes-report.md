---
demandId: conventions-20261218-contracts-app-conception-shapes
worker: contracts
date: 2026-12-18
status: done
shipped: ["v0.86.0 (local annotated tag, not pushed)", "commit 5c9a64c", "pinned worktree ../contracts-worktrees/v0.86.0", "schemas/factory/factory.app-conception.json", "schemas/factory/factory.app-conception-approval.json", "planner.brief-project-request conception and coverageWaivers", "planner.brief-project-response coverage", "planner.plan-issue requirements", "gen/ts and gen/python bindings", "tests/validate_conception.py", "run_all.py green, mvn 50 tests green, tsc --noEmit green"]
---

# Fulfillment - app conception shapes (v0.86.0)

State check first: latest tag was `v0.85.0` and no conception shape existed, so nothing was already shipped.

## What shipped (additive, minor)
- `factory/factory.app-conception` (closed): `specText`, `stack` {frontend, backend, database, reason}, `requirements` [{id `REQ-n`, text, source, firstRelease}], `firstRelease` {name, requirementIds}, `number`, `author`, `at`, `inputHash`, `hash`. The brief's hash rule is written in the description.
- `factory/factory.app-conception-approval` (closed): `{revision, hash, inputHash, at, actor}`.
- `planner.brief-project-request`: optional `conception` {revision, approval, requirements, firstRelease} and optional `coverageWaivers` [{requirementId, reason, at, actor}]. The conception item shapes are copied into `$defs`, because the contracts schemas do not `$ref` across files.
- `planner.brief-project-response`: optional `coverage` {requirements: [{id, tasks}], uncovered, waived}.
- Task provenance: the repo has no schema for the Provenance text. Provenance is a section of the task description. The planner's task draft is `planner.plan-issue`, so it gained an optional `requirements` list of REQ ids (unique, pattern `^REQ-[1-9][0-9]*$`). No new schema was needed.
- Version 0.86.0 in the three files; CHANGELOG entry. Python and TypeScript bindings generated, and the new modules are exported. Java has no factory or planner binding, so only its version moved.
- Tests: new `tests/validate_conception.py`, wired into `run_all.py`. It has a valid example and several invalid ones per shape. The old captured exchanges still validate.
- Evidence: `python tests/run_all.py` all validators passed; `mvn` 50 tests, 0 failures; `tsc --noEmit` clean.
- Commit `5c9a64c`, local annotated tag `v0.86.0`, pinned worktree `../contracts-worktrees/v0.86.0`. Nothing pushed.

## Limits worth knowing
- JSON Schema cannot check that every `firstRelease.requirementIds` entry names a requirement with `firstRelease` true, or that REQ ids are unique within a conception. The descriptions say the writer and the planner check this.
- `conception.requirements` and `conception.firstRelease` repeat the values inside `revision`, as the demand specified. The description says they must be equal.

## Owner steps (blocked on push)
`git push origin main v0.86.0`, then the D031 clean-install acceptance from the pushed tag in all three languages. Then the D043 origin demand to `conventions` ("close your consuming leg: re-pin and adopt"). The release is additive, so no consumer demands are obligatory.
