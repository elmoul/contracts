---
slug: java-binding-does-not-enforce-required
title: "Java binding doesn't enforce required"
type: fact
created: 2026-12-27
updated: 2026-12-27
provenance:
  runs: ["b096aaf6-38ec-4a6a-a1e4-d52c0f8be3e7"]
source: harvest
repeat_of: null
---
A generated Java type from the contracts bindings does not enforce the schema's required fields (seen on the treasury kill-switch status shape released in v0.103.0, including data.active). A Java consumer that needs those guarantees has to keep its own presence checks or validate against the schema. Do not tell a consumer that adopting the generated class replaces those checks. In the same release's install check, the TypeScript (strict tsc) and Python bindings did reject a value without data.active.
