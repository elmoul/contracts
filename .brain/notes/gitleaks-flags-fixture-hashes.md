---
slug: gitleaks-flags-fixture-hashes
title: "gitleaks fixture hashes"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-24
provenance:
  runs: []
  files: [".githooks/pre-commit"]
---
Hook rejects sha256 keys
The gitleaks hook in .githooks/pre-commit rejects sha256 idempotencyKey values in fixtures. Strip the flagged values and recompute them. Never bypass the hook.
