---
slug: closed-payloads-break-additive
title: "Closed payloads break"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-27
provenance:
  runs: ["c7fa4172-5bdd-464f-a98e-8ad27fe505bc", "7e1b4ff4-9b07-4d1c-b224-377183b4e3cf", "e8ba6824-81a8-41e9-9bf6-f36955c8ad13"]
  files: ["schemas", "CHANGELOG.md"]
  decisions: ["D031"]
---
New field breaks old readers
Schemas are closed (additionalProperties false). Old bindings (extra=forbid) and strict validators refuse the WHOLE answer on an unknown field, so a change is additive only for producers that omit it. The same holds for a raised limit (task-lessons answer 8 -> 16 items): older copies refuse longer answers and the plan or run gets no lessons.
Order: the consumer (e.g. Factory) re-pins and is rebuilt first, then the producer sends the new field or larger answer. Re-pinning early is safe. State the order in the fulfillment report, origin demand and CHANGELOG.md, and validate an example against the consumer's own schema copy. For a list field, say what absent means versus [].
