---
slug: bindings-ignore-if-then
title: "Bindings ignore if/then"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-27
provenance:
  runs: []
  files: ["gen/ts", "gen/python", "CHANGELOG.md", "DEPLOYMENT.md"]
---
Bindings skip if/then rules
TS and Python accept shapes the schema refuses via if/then or exactly-one-of. The generators emit those fields as optional, so only JSON Schema validation enforces the rule. When a release adds such a rule, say so in CHANGELOG.md and make the acceptance assert that the schema REJECTS the bad shape. Checking only that the good shape passes hides the gap: v0.35.0 nearly shipped believing its rules were enforced.
Prefer one field taking a oneOf of two shapes over a second field with an exactly-one-of rule.
