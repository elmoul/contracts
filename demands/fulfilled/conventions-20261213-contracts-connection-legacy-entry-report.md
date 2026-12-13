---
demandId: conventions-20261213-contracts-connection-legacy-entry
worker: contracts
date: 2026-12-13
status: done
shipped: ["tag v0.75.1 (local only, not pushed)", "schemas/launcher/connection.json: forge and account required only when source is connections or complete is true", "bindings: TypeScript (launcher-connection.ts, dist) and Python (launcher/connection.py) with forge and account optional; Java regenerates from the schema; versions 0.75.1", "CHANGELOG v0.75.1", "fixtures: valid legacy entry (name and key only); invalid connections record without forge, without account, incomplete connections record without either, complete legacy entry without them", "worktree ../contracts-worktrees/v0.75.1"]
---

# Fulfilment - legacy credentials entry as an incomplete connection

Checked first: not shipped (latest tag v0.75.0; `forge` and `account` were unconditionally required). Patch **v0.75.1**.

## Acceptance criteria

1. **Schema relaxed** - met. `required` is now `name, complete, source, createdAt, updatedAt`; an `allOf` holds the existing `complete: true` rule and a new one: `source: connections` or `complete: true` requires `forge` and `account`. A `legacy-credentials` record with `complete: false` needs only name, sshKey-if-present, complete, source, createdAt, updatedAt. Nothing else changed; the description states the rule.
2. **Fixtures** - met. Valid: `valid-legacy-entry-name-and-key-only.json` (no forge, account, identity or attribution). Invalid: `invalid-connections-without-forge.json`, `invalid-connections-without-account.json`, `invalid-complete-legacy-without-forge-account.json`, plus `invalid-connections-incomplete-without-forge-account.json`. Existing fixtures still pass.
3. **Tests, bindings, release** - met locally. `python tests/run_all.py` green; `mvn -f <abs>/gen/java/pom.xml test` 47 tests green; `npx tsc --noEmit` clean in `gen/ts`. CHANGELOG v0.75.1, tag v0.75.1, pinned worktree created. Nothing pushed.

## Limits to know

- TS and Python bindings were hand-edited (a two-field relaxation); the if/then rules are still not enforced by generated types.
- Bindings of consumers that pin v0.75.0 reject nothing new; they only see more records accepted once they re-pin.

## Not done / for the owner

Push `main` and `v0.75.1`. The D031 clean-install acceptance cannot run until the tag is on origin; repeat it per language after the push. No consumer demand raised (relaxing patch; origin re-pins from this report).
