---
slug: json-schema-cannot-cross-compare-fields-ship-reference-check
title: "Cross-field equality rules need a reference check in tests"
type: gotcha
created: 2026-12-14
updated: 2026-12-14
provenance:
  runs: ["fc11e26a-09b4-487e-a770-17dbe2ff2f95"]
  files: ["schemas/app/descriptor.json", "tests/run_all.py"]
source: harvest
repeat_of: null
---
JSON Schema cannot compare two fields (e.g. app.descriptor release.branch vs code.releaseBranch). Do not promise the schema rejects a mismatch. State the rule in the schema description and ship a reference check function in the validator test (release_branch_agrees). The disagreeing fixture is schema-valid and refused only by that check, so consumers must enforce it themselves. Say this plainly in the fulfilment report.
