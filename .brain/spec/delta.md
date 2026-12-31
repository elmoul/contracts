# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-31 against `53b2841b4072` from 3 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. 8: delete
Drift: planned-now-built-77307e3b
- | `work.changed` in `state.event`, fields as D181 lists them | D181 | a `contracts` demand |
Reason: `work.changed` was added to `state.event` in v0.106.0, so it is no longer planned.

## 2. 3: replace
Drift: code-vs-contract-634e174e
- | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review only; nothing compares `gen/` with a fresh regeneration; `CHANGELOG.md` |
+ | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review; `tools/bindings/bindings.py check` compares the TypeScript and Python files under `gen/` with `schemas/`; `CHANGELOG.md` |
Reason: A check for the TypeScript and Python bindings exists, while the section 8 CI diff-check row stays unchanged because the sources shown do not establish what `verify.yml` runs.

## 3. 6: replace
Drift: fact-mismatch-ae1e1c09
- | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json` and `gen/ts/package.json` |
+ | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json`, `tools/bindings/package.json` (TypeScript generators), `tools/bindings/requirements.txt` (Python generator) and `gen/ts/package.json` (TypeScript compiler) |
Reason: The TypeScript and Python generator versions are pinned under `tools/bindings/`, not in `gen/ts/package.json`.
