---
slug: python-regen-procedure
title: "Regenerate Python"
type: procedure
status: active
created: 2026-10-27
updated: 2026-12-23
provenance:
  runs: []
  files: ["gen/python", "DEPLOYMENT.md"]
---
datamodel-codegen 0.68.1 steps
1. Call it as python -m datamodel_code_generator. The shim does not run from Git Bash.
2. Pass --collapse-root-models, else array-of-pattern-string fields become list[ToItem].
3. For a cross-directory $ref (delivery -> ../app), copy both dirs into one temp dir and run directory mode on it. The output maps onto platform_contracts/{delivery,app} with real imports.
4. Directory mode emits plain Enum even with --use-specialized-enum, so sed the classes to StrEnum.
5. Diff for renamed classes (see python-regen-renames-enums).
New schemas: generate from a temp dir holding only the new files, copy the outputs in and export them in platform_contracts/__init__.py. Until then tests importing the module raise ImportError.
Per-schema commands are in DEPLOYMENT.md.
