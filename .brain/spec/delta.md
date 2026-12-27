# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-27 against `adc66b3fbd79` from 3 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. 8: replace
Drift: planned-now-built-2c758309
- | Regeneration of the bindings in CI, with a diff check against `gen/` | D179 | a `contracts` demand |
+ | Regeneration of the Java bindings in CI, with a diff check against `gen/java` | D179 | a `contracts` demand |
Reason: CI now regenerates and diff-checks the TypeScript and Python bindings, so only the Java part is still planned.

## 2. 3: replace
Drift: planned-now-built-2c758309
- | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review only; nothing compares `gen/` with a fresh regeneration; `CHANGELOG.md` |
+ | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | TypeScript and Python (including `dist/`): `tools/bindings/bindings.py check` in `verify.yml` compares them with a fresh regeneration; Java: review only; `CHANGELOG.md` |
Reason: The statement that nothing compares `gen/` with a fresh regeneration is no longer true for TypeScript and Python.

## 3. 6: replace
Drift: code-vs-contract-50743932
- | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json` and `gen/ts/package.json` |
+ | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json`, `tools/bindings/package.json` (TypeScript generators), `tools/bindings/requirements.txt` (Python generator) and `gen/ts/package.json` (TypeScript compiler) |
Reason: The TypeScript and Python generator versions are pinned under `tools/bindings/`, while `gen/ts/package.json` lists only the TypeScript compiler.
