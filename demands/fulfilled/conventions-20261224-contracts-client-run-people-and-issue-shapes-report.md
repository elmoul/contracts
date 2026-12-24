---
demandId: conventions-20261224-contracts-client-run-people-and-issue-shapes
worker: contracts
date: 2026-12-24
status: done
shipped:
  - "commit d50def5 on main: contracts v0.94.0 (additive minor)"
  - "annotated tag v0.94.0 on d50def5, local only, not pushed"
  - "pinned worktree ../contracts-worktrees/v0.94.0"
  - "commit b8252e1: origin demand contracts-20261224-conventions-adopt-client-run-people-and-issue-shapes"
  - "commit f86dca6: brain note"
---

# Fulfillment: prepared client runs, usage limits, a client's people and a client's issues

No earlier session had shipped this: the latest tag was v0.93.0 and none of the fields existed.

## Read this first: the order of the consumers

All changed schemas are closed, and factory reads run records and tasks strictly. Two demands of the chain can send a new field before factory knows it:

- **agent-runner** (package preparation) comes before factory's re-pin. If the running agent-runner writes `preparation` or `limit` first, factory on v0.93.0 refuses those run records.
- **youtrack** (client issues) does not wait for factory. If it sends `clientIssue` first, factory refuses those tasks.

Either reorder the demands or put the re-pinned factory live before the other two. `people` is already ordered correctly (factory, then control-plane). The origin demand carries these points.

## What shipped, per criterion

1. **`app.descriptor`**: optional `run` and `people` as asked. `path` allows `.` for the repository's root and is relative to the code repository, not the hexagon. An empty `packages` list is refused, because it would read as "prepare nothing"; that decision is the dispatch's `packages: none`. An account listed twice is refused. Two spellings that differ only in case cannot be caught by a schema, and the description tells consumers to compare without case.
2. **`registry.entry`**: optional `app.people`, the same shape (a test fails if the two drift). An entry with `run` is refused.
3. **Runner**: `packages` on the dispatch request; `preparation` and `limit` on the run record. `failed` needs a `reason`; `kept` and `fetched` need `toolchain` and `fingerprint`; `resetsAt` is absent when the CLI gave no time. A run ended by a limit keeps `state: failed`; `limit` is what tells it apart.
4. **`launcher/client-issues.read-result`** (new): the listed fields, with the conventions of `change-request.read-result` (same forge, reasons, 100 entries, 10000 characters, client text as data).
5. **The task shape**: what existed first. A plan (`planner.plan-issue`, `planner.plan-run`) is only for work the planner drafts, and a client issue becomes a task without one, so the `planner.*` shapes are unchanged. The task that factory and the console read is `delivery.issue`, which the planner serves. Added there: optional `clientIssue` {`forge`, `number`, `url`, `changed`}. "Closed or unassigned by the client" has no field; it stays a note on the task.
6. **Release**: versions, CHANGELOG with the adoption order, bindings, tests, local annotated tag, worktree.

## Added beyond the criteria

- **`complete` on the issues answer.** One long body sets `truncated`, and the planner could then no longer tell a closed issue from one that was left out. `complete` says it.
- **`packages` is part of the `requestHash`** (text of `runner.dispatch-reservation`, with a worked example). Otherwise "Start without packages" under an old key would replay the failed run. Hashes of requests without it are unchanged. agent-runner and any caller that computes the hash must follow.
- **`default: null` on the registry's `people`.** Without it the generated Java class serves `people: []` for every app as soon as control-plane re-pins, which would make the running factory refuse the registry. A Java test holds it.

## Checks run

- `python tests/run_all.py`: all validators passed; the new `validate_client_run.py` has 39 good and 116 bad cases.
- Java `mvn clean test`: 54 run, 0 failures. TypeScript build and `tsc --noEmit` passed.
- Compatibility: without the new fields, the structure of the five changed schemas equals v0.93.0. Against the new schemas, 14 real `app.yaml` files, the 41 live registry entries and the 8090 live run records all validate.
- Installed from the local tag: Python in a fresh venv, TypeScript in a scratch project from a clone, Java into a fresh Maven repository.

## Not done / caveats

- **Not pushed.** Nobody can pin v0.94.0 from GitHub until the owner pushes `main` and the tag. The D031 install from the GitHub address was therefore not run; the installs above used the local tag.
- **launcher `onboard-client`**: its receipt was not in this demand and is unchanged. It carries the proposed `app.yaml` as text (`appYaml`) and free steps, but no field of its own for `run`, `people` or "needs a toolchain that is not in the list".
- **Java constructors**: the all-argument constructors of `AppDescriptor` and `App` gained parameters. Code that calls them by position must be adapted at the re-pin.
- **Older gap, not touched**: agent-runner accepts and hashes a dispatch `timeoutMs` that `runner.dispatch-request` does not have.
- `PROGRESS.md` was not written: it is frozen (D143).
