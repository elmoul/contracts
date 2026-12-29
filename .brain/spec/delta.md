# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-29 against `43ea158e8d37` from 4 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. 3: replace
Drift: code-vs-contract-ef93d3df
- | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review only; nothing compares `gen/` with a fresh regeneration; `CHANGELOG.md` |
+ | Files under `gen/` are never edited by hand | D015, D179 | TypeScript and Python (including `dist/`): CI `verify.yml` runs `tools/bindings/bindings.py check` against a fresh regeneration; Java: review only |
Reason: The verify run now compares the TypeScript and Python bindings with the generator output, so only Java still relies on review.

## 2. 4: add
Drift: code-vs-contract-2a2388d0
+ | Treasury | `kill-switch.status` | treasury | none recorded | none recorded |
Reason: The `treasury/kill-switch.status` schema was released in v0.103.0 but has no family row; the owner is inferred from the schema path, and the drift item names no consumer or decision.

## 3. 6: replace
Drift: code-vs-contract-200811e9
- versions locked in `gen/java/pom.xml`, `openapitools.json` and `gen/ts/package.json`
+ TypeScript and Python generator versions locked in `tools/bindings/package.json` and `tools/bindings/requirements.txt`, other build versions in `gen/java/pom.xml`, `openapitools.json` and `gen/ts/package.json`
Reason: The TypeScript and Python generator versions are now pinned under `tools/bindings/`.

## 4. 8: replace
Drift: planned-now-built-9cd6d982
- | Regeneration of the bindings in CI, with a diff check against `gen/` | D179 | a `contracts` demand |
+ | Regeneration of the Java bindings in CI, with a diff check against `gen/java` | D179 | a `contracts` demand |
Reason: CI now checks the TypeScript and Python bindings, so only the Java check remains planned.
