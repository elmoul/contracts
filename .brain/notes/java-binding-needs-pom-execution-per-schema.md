---
slug: java-binding-needs-pom-execution-per-schema
title: "Java binding needs pom entry"
type: procedure
status: active
created: 2026-12-17
updated: 2026-12-17
provenance:
  runs: ["e66d3570-5085-448e-b7aa-57b59f386cf9", "f7ba84bc-e597-474c-b767-ea307e27f9b3"]
---
Java binding needs pom entry
Java bindings are not generated for every schema. Each needs its own jsonschema2pojo execution in gen/java/pom.xml (e.g. the owner-notice execution generating io.platform.contracts.observe.OwnerNotice). Add the execution, then a round-trip test in gen/java/src/test/java/io/platform/contracts/: a valid sample, a null optional field, and unknown-property rejection. Run mvn with an absolute pom path (see mvn-needs-absolute-pom-path).
A binding-only patch release changes no schema: bump the version in pom.xml, package.json and pyproject.toml and add a CHANGELOG entry naming the demand.
Schemas with no Java class (observe.finding/1, youtrack planner.plan-run and plan-summary) need only the Java version bump with no code change; still run mvn to confirm tests pass, and hand-edit gen/ts/dist/*.d.ts beside the .ts sources. See binding-coverage-uneven.
