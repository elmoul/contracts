---
demandId: conventions-20261226-contracts-rule-scope-uses
worker: contracts
date: 2026-12-26
status: done
shipped:
  - "3d71117 contracts v0.102.0: a conventions rule can be scoped to a technology (committed locally; not tagged, not pushed)"
  - "conventions/conventions.rule: optional applies_to.uses; TypeScript and Python bindings, 7 schema cases, 1 Java round-trip test, CHANGELOG v0.102.0"
---

# Report: a conventions rule can be scoped to a technology

`applies_to.uses` is allowed, shaped like `applies_to.repo`, and left out of the Java binding's output when unset. The version is 0.102.0 in the three version files. It was not there before this session.

## Evidence
- Before the schema change, the new cases failed: the validator refused `uses` as unknown, and the Java test did not compile.
- `python tests/run_all.py`: all validators passed.
- `mvn -f gen/java/pom.xml clean test`: 66 tests, 0 failures, 0 errors, 0 skipped.
- `gen/ts`: built, `tsc --noEmit --strict` passed.
- The Python module matches a fresh `datamodel-codegen` run, apart from the class names and `StrEnum`, which were there before.

## Choices
- The description asks for lower case, but the schema does not enforce it: the demand asks for the shape of `repo`, which takes any non-empty string.

## To know
- The TypeScript build rewrote unrelated `dist/brain-*` and `dist/planner-*` files; those were put back.
- Left for the architect: the tag, its worktree, the install test from the tag, and the demand that asks the origin to re-pin.
- control-plane must re-pin before any rule in `rules.yaml` gets `uses`, as the demand says.
