---
slug: hand-written-bindings-when-no-codegen-for-planner
title: "Planner schemas: hand-write TS/Python bindings, no Java"
type: fact
created: 2026-12-17
updated: 2026-12-17
provenance:
  runs: ["e709aebe-de5e-4222-9468-ac3ed7abe5b3"]
  files: ["schemas/youtrack/planner.brief-plan-summary.json", "tests/validate_observe.py", "gen/ts/index.ts", "gen/python/platform_contracts/__init__.py"]
source: harvest
repeat_of: null
---
For youtrack/planner.* schemas (e.g. planner.brief-plan-summary) there is no Java binding, so a release only bumps gen/java/pom.xml version. TS (gen/ts/<name>.ts, dist .d.ts/.js, index.ts export) and Python (gen/python/platform_contracts/youtrack/<name>.py plus __init__.py import) were added by hand in the style of generated files. List endpoints of the planner answer {"data": [...]}; only the item schema is a contract, no list schema (same as planner.plan-summary). Add valid/invalid cases to tests/validate_observe.py.
