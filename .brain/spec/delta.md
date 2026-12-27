# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-27 against `1552945824b4` from 3 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. 3. Boundaries: replace
Drift: planned-now-built-25082464
- | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | review only; nothing compares `gen/` with a fresh regeneration; `CHANGELOG.md` |
+ | Files under `gen/` are never edited by hand. NOT MET: small releases changed the TypeScript and Python bindings by hand | D015, D179 | CI: `tools/bindings/bindings.py check`, run by `verify.yml`, compares the TypeScript and Python bindings with a fresh regeneration, except 9 files; review only for Java and those files; `CHANGELOG.md` |
Reason: The CI check now compares the TypeScript and Python bindings with a fresh regeneration, so only Java and the 9 excepted files still rest on review.

## 2. 8. Planned, not built: replace
Drift: planned-now-built-25082464
- | Regeneration of the bindings in CI, with a diff check against `gen/` | D179 | a `contracts` demand |
+ | Regeneration in CI, with a diff check against `gen/`, of the Java bindings and of the 9 TypeScript and Python files excepted from the check | D179 | a `contracts` demand |
Reason: The TypeScript and Python check is built as of v0.103.0, so only the uncovered part remains planned.

## 3. 6. Dependencies: replace
Drift: fact-mismatch-b80aa36b
- | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json` and `gen/ts/package.json` |
+ | Build | Maven with jsonschema2pojo; openapi-generator CLI through npx; json-schema-to-typescript, openapi-typescript, the TypeScript compiler; datamodel-code-generator; Python `jsonschema`; JUnit | release blocked until regenerated; versions locked in `gen/java/pom.xml`, `openapitools.json`, `tools/bindings/package.json` (TypeScript generators), `tools/bindings/requirements.txt` (Python generator) and `gen/ts/package.json` (TypeScript compiler) |
Reason: The TypeScript and Python generators are pinned under `tools/bindings/`, while `gen/ts/package.json` pins only the compiler.

## 4. 4. Interfaces: add
Drift: code-vs-contract-bbcd7f85
+ | Treasury | `kill-switch.status` | treasury | none recorded | none recorded |
Reason: v0.103.0 added `treasury/kill-switch.status` without an interface row; the owner is inferred from the schema's `treasury/` path, and the drift item names no consumer or decision.
