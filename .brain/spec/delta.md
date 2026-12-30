# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-30 against `9c36b739071a` from 3 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. 8: delete
Drift: planned-now-built-26c81e81
- | `work.changed` in `state.event`, fields as D181 lists them | D181 | a `contracts` demand |
Reason: `work.changed` was added to `state.event` in v0.106.0, so it is no longer planned.

## 2. 3: replace
Drift: code-vs-contract-907a1640
- | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review only; nothing compares `gen/` with a fresh regeneration; `CHANGELOG.md` |
+ | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review; `tools/bindings/bindings.py check` compares the TypeScript and Python files with `schemas/`; `CHANGELOG.md` |
Reason: A check of the TypeScript and Python files against `schemas/` exists, so the statement that nothing compares them is false.

## 3. 6: replace
Drift: code-vs-contract-52a5e57b
- release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json` and `gen/ts/package.json` |
+ release blocked until regenerated; TypeScript generator versions locked in `tools/bindings/package.json`, the Python generator in `tools/bindings/requirements.txt`, other build versions in `gen/java/pom.xml`, `openapitools.json` and `gen/ts/package.json` |
Reason: The TypeScript and Python generators are pinned under `tools/bindings/`, which the current list of lock files omits.
