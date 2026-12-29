---
slug: added-field-breaks-java-constructor-callers
title: "A new optional field can break Java consumers at compile time"
type: gotcha
created: 2026-12-29
updated: 2026-12-29
provenance:
  runs: ["a301a750-2386-4a97-8dc3-ba868662ed8c"]
  files: ["schemas/app/usage.event.json", "gen/java/pom.xml"]
source: harvest
repeat_of: null
---
A schema change that is additive for JSON can still be source-breaking for Java consumers that build the generated class through its constructor. Seen with app/usage.event in v0.105.0: the optional runId, cacheWriteTokens and cacheReadTokens were added, the same required fields were kept and every earlier-valid event stayed valid, but ai-gateway will not compile after moving to that release until its UsageEvent constructor calls get three more arguments. When adding a field, search the consumers for constructor calls of the generated class, not only for readers of the payload, and name the call sites in the delivery report so the re-pin work includes them.
