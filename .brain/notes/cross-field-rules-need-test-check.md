---
slug: cross-field-rules-need-test-check
title: "Rules schemas can't hold"
type: gotcha
status: active
created: 2026-12-14
updated: 2026-12-27
provenance:
  runs: ["fc11e26a-09b4-487e-a770-17dbe2ff2f95", "e8ba6824-81a8-41e9-9bf6-f36955c8ad13"]
---
Schemas cannot compare fields
JSON Schema cannot compare two fields (e.g. app.descriptor release.branch vs code.releaseBranch). Do not promise the schema rejects a mismatch. State the rule in the description and ship a reference check in the validator test (release_branch_agrees); consumers must enforce it themselves. Say so in the fulfilment report.
Allocation rules are the same: brain.task-lessons enforces only the total cap (16). Per-kind places (own 8, shelf 3, every-task 5), the 6,000-character budget order and tie rules live in the description, and the runner implements them. Change description, CHANGELOG and fixtures together, and flag unspecified cases to the architect.
