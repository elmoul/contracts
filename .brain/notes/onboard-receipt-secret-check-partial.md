---
slug: onboard-receipt-secret-check-partial
title: "Receipt secret checks"
type: fact
status: active
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["54853546-7cc5-4f54-8d8b-bde1faefea87"]
---
Schema-valid is not secret-free
launcher/onboard-client-receipt refuses only recognisable tokens, private keys and common key-file paths (path fields and free-text lines). An unusually named key file in a free-text line validates. The launcher must still scrub its output before building a receipt.
