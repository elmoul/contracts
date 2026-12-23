---
slug: launcher-receipt-oneof-no-java-class
title: "Top-level oneOf schemas get no Java class"
type: gotcha
status: retired
created: 2026-12-13
updated: 2026-12-23
provenance:
  runs: []
---
jsonschema2pojo emits no Java class for a top-level oneOf
A schema whose top level is a oneOf (e.g. schemas/launcher/publication-receipt.json) gets TypeScript and Python bindings but no Java class. If a demand asks for a Java binding of such a schema, say in the report that it is missing, or restructure the schema. Do not hunt for it as a codegen bug. See binding-coverage-uneven.

Retired 2026-12-23: merged into binding-coverage-uneven.
