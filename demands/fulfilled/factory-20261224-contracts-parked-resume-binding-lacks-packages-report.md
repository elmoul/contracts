---
demandId: factory-20261224-contracts-parked-resume-binding-lacks-packages
worker: contracts
date: 2026-12-24
status: done
shipped:
  - "commit 6709591 on main: contracts v0.95.1 (fix), packages on the parked resume dispatch in the Python and TypeScript bindings"
  - "annotated tag v0.95.1, local only, not pushed"
  - "pinned worktree ../contracts-worktrees/v0.95.1"
  - "commit 623ee45: origin demand contracts-20261224-factory-adopt-parked-resume-packages"
---

# Fulfillment: the parked resume binding accepts dispatch.packages

No earlier session had shipped this: the latest tag was v0.95.0 and its `Dispatch` had no `packages`.

## Criteria

- `parked_resume_request.Dispatch` has the optional `packages` (`prepared` or `none`).
- `tests/validate_parked.py` compares the JSON schema of `Dispatch` with that of `RunnerDispatchRequest`, apart from the required `dispatchKey`. It failed on `packages` before the fix and passes now.
- Version 0.95.1 in Java, TypeScript and Python, with a CHANGELOG entry. It is released locally only.

## Also changed

The TypeScript copy of the same shape missed `packages` too, and is fixed. No automated test compares the TypeScript copy. The bindings were edited by hand, not regenerated.

## Checks run

- `python tests/run_all.py`: all validators passed.
- Java `mvn clean test`: 55 run, 0 failures. TypeScript `tsc --noEmit` and build passed.
- Installed from the local tag: Python in a fresh venv (`Dispatch(packages='none')` accepted), TypeScript in a scratch consumer, Java into a fresh Maven repository (tests skipped there).

## Not done

- **Not pushed.** Nobody can pin v0.95.1 from GitHub until the owner pushes `main` and the tag. The D031 install from the GitHub address was therefore not run.
- A build also rewrites the committed `gen/ts/dist/planner-*.d.ts` files. That gap is older and I left them as they were.
