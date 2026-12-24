---
demandId: conventions-20261224-contracts-rule-scope-repo
worker: contracts
date: 2026-12-24
status: done
shipped:
  - "commit e97debb on main: contracts v0.95.0 (additive minor), optional applies_to.repo on conventions.rule"
  - "annotated tag v0.95.0, local only, not pushed"
  - "pinned worktree ../contracts-worktrees/v0.95.0"
  - "commit a729c6d: origin demand contracts-20261224-conventions-adopt-rule-scope-repo"
---

# Fulfillment: a conventions rule can be scoped to named repos

No earlier session had shipped this: the latest tag was v0.94.0 and `applies_to` had no `repo`.

## What shipped

- `applies_to.repo`: optional array of non-empty strings. `{repo: [dashboard]}` validates; an unknown key is still refused.
- Java, TypeScript and Python versions at 0.95.0, with bindings and a CHANGELOG entry.
- Test cases for the scope and its refusals, and a Java round-trip test.
- One addition beyond the shape of `kind`: `default: null`, so the Java binding leaves an unset `repo` out instead of serving `repo: []` on every rule, which a reader on an older pin would refuse.

## Checks run

- `python tests/run_all.py`: all validators passed.
- Java `mvn clean test`: 55 run, 0 failures. TypeScript build and `tsc --noEmit` passed.
- The `applies_to` objects in the live `conventions/rules.yaml` (18 rules use `repo`) all validate. Whole rules were not validated, and control-plane's `RealCatalogTest` was not run.
- Installed from the local tag: Python in a fresh venv, TypeScript in a scratch project from a clone (strict `tsc`), Java into a fresh Maven repository.

## Not done / caveats

- **Not pushed.** Nobody can pin v0.95.0 from GitHub until the owner pushes `main` and the tag. The D031 install from the GitHub address was therefore not run.
- **Older gap, not touched:** the committed `gen/ts/dist/planner-*.d.ts` files differ from what a build produces now. I left them as they were.
