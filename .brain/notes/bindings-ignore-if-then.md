---
slug: bindings-ignore-if-then
title: "Bindings skip rules"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-28
provenance:
  runs: ["b096aaf6-38ec-4a6a-a1e4-d52c0f8be3e7"]
  files: ["gen/ts", "gen/python", "CHANGELOG.md", "DEPLOYMENT.md"]
---
Bindings skip some schema rules
TS and Python accept shapes the schema refuses via if/then or exactly-one-of. The generators emit those fields as optional, so only JSON Schema validation enforces the rule. When a release adds such a rule, say so in CHANGELOG.md and make the acceptance assert that the schema REJECTS the bad shape. Checking only that the good shape passes hides the gap.
Prefer one field taking a oneOf of two shapes over a second field with an exactly-one-of rule.
Generated Java classes also do not enforce required fields (seen on treasury's kill-switch status, v0.103.0, data.active, which TS strict tsc and Python did reject). A Java consumer keeps its own presence checks or validates against the schema; do not tell it the generated class replaces them.
