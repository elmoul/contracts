---
demandId: conventions-20261224-contracts-registry-app-display-name
worker: contracts
date: 2026-12-24
status: done
shipped:
  - "commit f59a422 on main: contracts v0.93.0 (additive minor), optional app.display on control-plane/registry.entry"
  - "annotated tag v0.93.0, local only, not pushed"
  - "pinned worktree ../contracts-worktrees/v0.93.0"
  - "commit 7b09129: origin demand contracts-20261224-conventions-adopt-registry-app-display-name"
  - "commit 7fc23c2: brain note"
---

# Fulfillment: the app's real name in the registry entry

No earlier session had shipped this: the latest tag was v0.92.0 and `app` had no `display`.

## What shipped

- `app.display`: optional string, 1 to 80 characters, described as the descriptor's `display`. Entries without it still validate.
- Java, TypeScript and Python versions at 0.93.0, with bindings and a CHANGELOG entry that says strict consumers (factory) re-pin before control-plane serves the field.
- Test cases with and without the field, plus refusals of an empty and an 81-character value.

## Checks run

- `python tests/run_all.py`: all validators passed.
- `mvn clean test`: 50 run, 0 failures. `tsc --noEmit` and the TypeScript build passed.
- Python: the `App` model accepts `display` (run from the working tree).

## What the origin must know

- **Push first.** The tag and commits are local; nobody can pin v0.93.0 from GitHub until the owner pushes.
- **Length limit.** `app.descriptor` puts no maximum on `display`, the registry entry allows 80. control-plane must handle a longer name (shorten or leave out), or the descriptor needs its own limit in a later release.
- **Java constructor.** The generated all-argument `App` constructor gained a parameter after `name`. Java code that calls it positionally needs the new argument when it re-pins.

## Not done / caveats

- No D031 install from the tagged URL, since the tag is not pushed.
