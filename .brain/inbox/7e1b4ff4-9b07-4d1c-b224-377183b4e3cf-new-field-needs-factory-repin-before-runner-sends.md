---
slug: new-field-needs-factory-repin-before-runner-sends
title: "Re-pin before sending new field"
type: gotcha
created: 2026-12-26
updated: 2026-12-26
provenance:
  runs: ["7e1b4ff4-9b07-4d1c-b224-377183b4e3cf"]
  files: ["schemas/agent-runner/brain.task-lessons.json", "CHANGELOG.md"]
source: harvest
repeat_of: closed-payloads-break-additive
---
Adding an optional field to a closed consumer-facing answer shape (e.g. brain.task-lessons `pinned`) is only safe in order: consumers such as the Factory validate against their own pinned schema copy and refuse the WHOLE answer on an unknown field, so the plan/run proceeds with no lessons. The consumer must re-pin first, then the runner may send the field. State the adoption order in the CHANGELOG and the report. Verify by validating an example against the consumer's own copy of the schema before release.
