---
slug: date-time-format-not-checked
title: "date-time not checked by schema checker"
type: gotcha
created: 2026-12-30
updated: 2026-12-30
provenance:
  runs: ["455d6b38-f7df-4cd3-8fa6-82a41a6f6f8a"]
  files: ["tests/fixtures/ai-connection"]
source: harvest
repeat_of: date-time-format-not-checked
repeat_kind: fact-again
---
Met again on the AI connection fixtures: the schema checker could not check date formats, so the bad-date invalid examples were checked by the Python binding only.
