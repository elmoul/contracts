---
slug: setup-receipt-allof-items-codegen-breaks
title: "Top-level allOf over array items breaks codegen in setup-receipt"
type: gotcha
created: 2026-12-22
updated: 2026-12-22
provenance:
  runs: ["6236db08-66e5-4680-8f11-2a1091661a16"]
  files: ["schemas/launcher/setup-receipt.json"]
source: harvest
repeat_of: null
---
While adding launcher/setup-receipt, a top-level allOf applied over array `items` made datamodel-codegen fail with a traceback during Python regen (a related learning file for this was added in the diff). The fix was to rewrite the schema by script (normalise CRLF to LF, then cut the allOf block out) and express the per-step rules another way. Before regenerating, check that no schema puts allOf over array items at top level. If one does, restructure it first.
