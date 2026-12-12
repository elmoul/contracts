---
slug: python-regen-needs-new-schema-in-init
title: "New schemas need Python regen with a per-schema input dir before tests import them"
type: gotcha
created: 2026-12-12
updated: 2026-12-12
provenance:
  runs: ["07134490-4deb-4b2c-b6ab-39ca42e1033a"]
  files: ["gen/python/platform_contracts/__init__.py", "schemas/agent-runner"]
source: harvest
repeat_of: null
---
After adding schemas under schemas/agent-runner/, tests that import platform_contracts.agent_runner.<name> fail with ImportError until the Python bindings are regenerated and gen/python/platform_contracts/__init__.py exports the new modules. Regenerate with datamodel-codegen from a temp dir holding only the new schema files, then copy the outputs in. Run tests only after the regen.
