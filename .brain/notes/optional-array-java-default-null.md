---
slug: optional-array-java-default-null
title: "Optional list sends []"
type: gotcha
status: active
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["f80e29ae-a09c-489b-8ea2-67b6e6a0c521"]
---
Set default null on new arrays
jsonschema2pojo initialises List/Set fields to empty and the classes only drop nulls, so an unset optional array serialises as []. A producer that merely re-pins then sends the new field and a strict consumer on an older pin refuses the document (registry.entry app.people would have broken Factory's registry read in v0.94.0).
Put "default": null on the property and add a Java round-trip test that an unset field is omitted (e.g. ConventionsContractsRoundTripTest).
