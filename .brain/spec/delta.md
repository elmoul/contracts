# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2027-01-01 against `b3f8ff3aa5d8` from 3 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. 3: replace
Drift: code-vs-contract-6ffe4d45
- | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review only; nothing compares `gen/` with a fresh regeneration; `CHANGELOG.md` |
+ | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | `python tools/bindings/bindings.py check` compares the TypeScript and Python bindings with `schemas/`; Java by review only; `CHANGELOG.md` |
Reason: A check comparing the TypeScript and Python files with `schemas/` exists, so the claim that nothing compares `gen/` is no longer true.

## 2. 6: replace
Drift: fact-mismatch-ae1e1c09
- | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json` and `gen/ts/package.json` |
+ | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json`, `tools/bindings/package.json` (TypeScript generators), `tools/bindings/requirements.txt` (Python generator) and `gen/ts/package.json` (TypeScript compiler) |
Reason: The TypeScript and Python generator versions are pinned under `tools/bindings/`, while `gen/ts/package.json` lists only `typescript`.

## 3. 8: delete
Drift: planned-now-built-195d2983
- | `work.changed` in `state.event`, fields as D181 lists them | D181 | a `contracts` demand |
Reason: `work.changed` was added in v0.106.0 and has a tracked Java binding, so it is no longer planned.
