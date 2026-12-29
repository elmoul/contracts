# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-29 against `e9803de893d0` from 4 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. 3: replace
Drift: code-vs-contract-c1e91ac4
- | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review only; nothing compares `gen/` with a fresh regeneration; `CHANGELOG.md` |
+ | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review; `tools/bindings/bindings.py check` compares the TypeScript and Python bindings with `schemas/`; `CHANGELOG.md` |
Reason: `bindings.py check` does compare the TypeScript and Python files with `schemas/`; CI execution is not claimed because `verify.yml` was not read, so the section 8 CI item stays.

## 2. 4: add
Drift: code-vs-contract-8d879d44
+ | Treasury | `treasury/kill-switch.status` | treasury | not recorded | none recorded |
Reason: v0.103.0 added this contract, so it goes in a new row after the AI gateway row; the producer is inferred from the `treasury/` prefix, and the drift item names no consumers or decision, so confirm these cells when applying.

## 3. 6: replace
Drift: code-vs-contract-231fdac9
- | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json` and `gen/ts/package.json` |
+ | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json`, `tools/bindings/package.json`, `tools/bindings/requirements.txt` and, for the TypeScript compiler, `gen/ts/package.json` |
Reason: The TypeScript and Python generators are pinned under `tools/bindings/`, while `gen/ts/package.json` lists only `typescript`.

## 4. 8: delete
Drift: planned-now-built-6d36f46b
- | `work.changed` in `state.event`, fields as D181 lists them | D181 | a `contracts` demand |
Reason: v0.106.0 added `work.changed`, so it is no longer planned.
