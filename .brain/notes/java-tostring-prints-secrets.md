---
slug: java-tostring-prints-secrets
title: "Java toString secrets"
type: gotcha
status: active
created: 2026-12-30
updated: 2026-12-30
provenance:
  runs: ["455d6b38-f7df-4cd3-8fa6-82a41a6f6f8a"]
---
Generated toString shows secrets
A 'never logged, never stored' rule in a schema field description is not enforced by the bindings. Generated Java classes print every value in toString(), sensitive ones included. Seen with the AI sign-in shapes in schemas/agent-runner/, where url, userCode and code are printed.
When adding a schema that carries a secret or one-time code, warn the consumer in the delivery report not to log the object whole.
