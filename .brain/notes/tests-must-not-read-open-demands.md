---
slug: tests-must-not-read-open-demands
title: "Tests and demand files"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-24
provenance:
  runs: []
  files: ["tests/validate_demand.py", "demands/archive"]
---
Tests: no open demand files
Archiving moves a demand to demands/archive/, so never point a test at an open one. Archiving demands/2026-09-14-factory-repin-interface-extraction.md broke validate_demand.py and DemandDispatchOrderContractsTest; validate_demand.py was repointed to demands/archive/ on 2026-09-26. If a test fails on that path, reproduce it on a clean checkout before assuming you caused it.
