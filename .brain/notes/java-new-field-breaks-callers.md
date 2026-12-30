---
slug: java-new-field-breaks-callers
title: "Java callers break"
type: gotcha
status: active
created: 2026-12-30
updated: 2026-12-30
provenance:
  runs: ["a301a750-2386-4a97-8dc3-ba868662ed8c"]
---
New field breaks constructor calls
An optional field that is additive for JSON can still be source-breaking for Java: the generated class's all-args constructor changes. With app/usage.event in v0.105.0 (optional runId, cacheWriteTokens, cacheReadTokens) every earlier-valid event stayed valid, but ai-gateway will not compile on that release until its UsageEvent constructor calls get three more arguments.
When adding a field, search consumers for constructor calls of the generated class, not only for payload readers, and name the call sites in the delivery report so the re-pin work includes them.
