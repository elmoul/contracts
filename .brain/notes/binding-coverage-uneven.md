---
slug: binding-coverage-uneven
title: "Binding coverage gaps"
type: fact
status: active
created: 2026-10-27
updated: 2026-12-23
provenance:
  runs: []
  files: ["gen/java", "gen/ts", "gen/python"]
---
Not every language has each
Check each gen/ language has a binding for the schema before scoping a release. As of 2026-10-26 Java had none for the delivery, factory or youtrack planner schemas, nor runner dispatch, reservation and run-record. A demand naming a binding as its re-pin target may mean you must add it.
jsonschema2pojo emits no Java class for a top-level oneOf (e.g. launcher/publication-receipt.json). If a demand asks for one, report it missing or restructure the schema.
