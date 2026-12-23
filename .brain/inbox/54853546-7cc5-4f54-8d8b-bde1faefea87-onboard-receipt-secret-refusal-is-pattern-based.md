---
slug: onboard-receipt-secret-refusal-is-pattern-based
title: "Onboard receipt secret checks are partial"
type: gotcha
created: 2026-12-23
updated: 2026-12-23
provenance:
  runs: ["54853546-7cc5-4f54-8d8b-bde1faefea87"]
  files: ["schemas/launcher/onboard-client-receipt.json"]
source: harvest
repeat_of: null
---
launcher/onboard-client-receipt rejects only recognisable tokens, private keys and common key-file paths (in path fields and in free-text lines). A key file with an unusual name inside a free-text line passes schema validation. The launcher must still scrub its output before building a receipt. Don't treat a schema-valid receipt as proof that it holds no secrets.
