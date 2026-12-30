---
slug: generated-java-tostring-prints-secret-fields
title: "Generated Java toString prints secret fields"
type: gotcha
created: 2026-12-30
updated: 2026-12-30
provenance:
  runs: ["455d6b38-f7df-4cd3-8fa6-82a41a6f6f8a"]
  files: ["schemas/agent-runner/ai.sign-in.json", "schemas/agent-runner/ai.sign-in-code.json"]
source: harvest
repeat_of: null
---
A "never logged, never stored" rule written in a schema field description is not enforced by the bindings. The generated Java classes print every value in toString(), including sensitive ones. Seen with the AI sign-in shapes in schemas/agent-runner/, where url, userCode and code are printed. When adding a schema that carries a secret or one-time code, warn the consumer (in the delivery report) not to log the object whole.
