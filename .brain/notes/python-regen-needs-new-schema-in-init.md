---
slug: python-regen-needs-new-schema-in-init
title: "New schemas need Python regen before tests"
type: gotcha
status: retired
created: 2026-12-13
updated: 2026-12-23
provenance:
  runs: []
---
Tests importing a new schema's Python module fail until regen
After adding schemas under schemas/agent-runner/, tests importing platform_contracts.agent_runner.<name> raise ImportError until the Python bindings are regenerated and gen/python/platform_contracts/__init__.py exports the new modules. Run datamodel-codegen from a temp dir holding only the new schema files, then copy the outputs in (see python-regen-procedure). Run tests only after the regen.

Retired 2026-12-23: merged into python-regen-procedure.
