---
slug: hand-written-bindings-when-no-codegen-for-planner
title: "Planner bindings by hand"
type: fact
status: active
created: 2026-12-18
updated: 2026-12-18
provenance:
  runs: ["e709aebe-de5e-4222-9468-ac3ed7abe5b3"]
---
Planner schemas: hand-write TS/Python, no Java
For youtrack/planner.* schemas (e.g. planner.brief-plan-summary) there is no Java binding, so a release only bumps the gen/java/pom.xml version. TS (gen/ts/<name>.ts, dist .d.ts/.js, index.ts export) and Python (gen/python/platform_contracts/youtrack/<name>.py plus __init__.py import) are added by hand in the style of generated files. Planner list endpoints answer {"data": [...]}; only the item schema is a contract, there is no list schema. Add valid and invalid cases to tests/validate_observe.py.
