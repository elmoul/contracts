# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-30 against `fe0906221c9e` from 3 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. 3: replace
Drift: code-vs-contract-816af0ed
- | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review only; nothing compares `gen/` with a fresh regeneration; `CHANGELOG.md` |
+ | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review; `tools/bindings/bindings.py check` compares the TypeScript and Python bindings with `schemas/`; nothing compares `gen/java` with a fresh regeneration; `CHANGELOG.md` |
Reason: The repository has a check for the TypeScript and Python bindings, so the statement that nothing compares `gen/` with a regeneration is false for them.

## 2. 6: replace
Drift: code-vs-contract-ae1e1c09
- | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json` and `gen/ts/package.json` |
+ | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json`, `gen/ts/package.json` (the TypeScript compiler), `tools/bindings/package.json` (the TypeScript generators) and `tools/bindings/requirements.txt` (the Python generator) |
Reason: The TypeScript and Python generator versions are pinned under `tools/bindings/`, not in `gen/ts/package.json`.

## 3. 8: delete
Drift: planned-now-built-0db51c87
- | `work.changed` in `state.event`, fields as D181 lists them | D181 | a `contracts` demand |
Reason: `work.changed` was added to `state.event` in v0.106.0, so it is no longer planned.
