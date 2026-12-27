---
slug: binding-coverage-uneven
title: "Binding coverage gaps"
type: fact
status: active
created: 2026-10-27
updated: 2026-12-27
provenance:
  runs: ["f9f06d82-4bdd-4cd7-b6e7-78de573ff594"]
  files: ["gen/java", "gen/ts", "gen/python"]
---
Not every language has each
Check each gen/ language has a binding for the schema before scoping a release. As of 2026-10-26 Java had none for the delivery, factory or youtrack planner schemas, nor runner dispatch, reservation and run-record. A demand naming a binding as its re-pin target may mean you must add it.
The agent-runner brain.* schemas (e.g. brain.task-lessons and its request, v0.98.0) also have no Java binding: ship TypeScript and Python, and add no pom execution unless the demand asks. The three version files are still bumped together.
jsonschema2pojo emits no Java class for a top-level oneOf (e.g. launcher/publication-receipt.json). If a demand asks for one, report it missing or restructure the schema.
Planner list endpoints answer {"data": [...]}; only the item schema is a contract. Test cases go in tests/validate_observe.py.
