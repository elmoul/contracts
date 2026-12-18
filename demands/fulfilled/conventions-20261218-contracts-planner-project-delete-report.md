---
demandId: conventions-20261218-contracts-planner-project-delete
worker: contracts
date: 2026-12-18
status: done
shipped: ["v0.88.0 (local annotated tag, not pushed)", "commit 04b5aff", "pinned worktree ../contracts-worktrees/v0.88.0", "schemas/youtrack/planner.project-delete-request.json and planner.project-delete-response.json", "gen/ts and gen/python bindings (hand-written; Java has no planner binding, version only)", "tests/validate_planner_project_delete.py wired into run_all.py", "run_all.py green, mvn tests green, tsc --noEmit green"]
---

# Fulfillment - planner project delete shapes (v0.88.0)

State check first: latest tag was `v0.87.0` and no project-delete shape existed, so nothing was already shipped.

## What shipped (additive, minor)
- `planner.project-delete-request` {projectKey, appName, harvestId, confirmName, requestedBy}: closed, all required. Each field's description says why it exists (target, ownership check, origin proof, typed confirmation, audit). `confirmName == appName` is a cross-field rule a schema cannot state; it is documented, the planner enforces it (`name-mismatch`), and the test checks the pair.
- `planner.project-delete-response` {projectKey, outcome: deleted | already-absent | refused, deletedIssues >= 0, at, reason}: closed. `reason` is the closed set not-brief-created / name-mismatch / youtrack-refused, required exactly when `outcome` is `refused` and forbidden otherwise (if/then/else). A refusal is an answer; transport errors stay `planner.error`.
- Version 0.88.0 in the three files; CHANGELOG entry; TS (`.ts`, `dist/.d.ts`, `.js`, index exports) and Python modules plus `__init__` exports; Java only its version.
- Evidence: `python tests/run_all.py` all validators passed; `mvn` test exit 0; `tsc --noEmit` clean; Python import smoke test OK.
- Commit `04b5aff`, local annotated tag `v0.88.0`, pinned worktree created. Nothing pushed.

## Owner steps (blocked on push)
`git push origin main v0.88.0`, then the D031 clean-install acceptance from the pushed tag in all three languages, then the D043 origin demand to `youtrack` ("close your consuming leg: re-pin and adopt"). Additive, so no fleet-wide demands.
