---
slug: optional-array-needs-java-default-null
title: "Optional array fields need default null for Java"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["f80e29ae-a09c-489b-8ea2-67b6e6a0c521"]
  files: ["schemas/conventions/conventions.rule.json", "gen/java"]
source: harvest
repeat_of: null
---
When adding an optional array property to a schema (e.g. conventions.rule applies_to.repo), set `default: null` on it. Without it the generated Java binding initializes the field to an empty list and serializes `repo: []` on every object, which readers on an older contracts version (closed payloads) refuse. Add a round-trip assertion in the Java test (e.g. ConventionsContractsRoundTripTest) that an unset field is omitted.
