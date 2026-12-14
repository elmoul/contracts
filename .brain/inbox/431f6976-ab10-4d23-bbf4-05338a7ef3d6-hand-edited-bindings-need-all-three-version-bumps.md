---
slug: hand-edited-bindings-need-all-three-version-bumps
title: "Release bumps three version files even without a Java binding"
type: procedure
created: 2026-12-14
updated: 2026-12-14
provenance:
  runs: ["431f6976-ab10-4d23-bbf4-05338a7ef3d6"]
  files: ["gen/ts/package.json", "gen/python/pyproject.toml", "gen/java/pom.xml", "tests/run_all.py"]
source: harvest
repeat_of: null
---
A release bumps the repo-wide version in gen/ts/package.json, gen/python/pyproject.toml and gen/java/pom.xml, even when the schema has no Java binding. For an additive optional field on an existing schema, the TS binding (gen/ts/<name>.ts and gen/ts/dist/<name>.d.ts) and the Python class (gen/python/<app>/<name>.py) can be edited by hand instead of regenerated. That avoids regen churn. Maven need not run when the Java binding is unchanged. After the edit, run `python tests/run_all.py` and `npx tsc --noEmit`, and register any new tests/validate_*.py in tests/run_all.py.
