---
slug: java-binding-needs-pom-execution-per-schema
title: "A new Java binding needs its own jsonschema2pojo execution in gen/java/pom.xml"
type: procedure
created: 2026-12-16
updated: 2026-12-16
provenance:
  runs: ["e66d3570-5085-448e-b7aa-57b59f386cf9"]
  files: ["gen/java/pom.xml", "gen/java/src/test/java/io/platform/contracts/OwnerNoticeContractsTest.java", "CHANGELOG.md"]
source: harvest
repeat_of: null
---
Java bindings are not generated automatically for every schema. Each schema needs its own execution entry in gen/java/pom.xml (for example the owner-notice execution, which generates io.platform.contracts.observe.OwnerNotice). Add the execution, then add a round-trip test in gen/java/src/test/java/io/platform/contracts/ that covers a valid sample, a null optional field and an unknown-property rejection. Run mvn with an absolute pom path (see mvn-needs-absolute-pom-path). A binding-only patch release changes no schema. Bump the version in the pom, package.json and pyproject.toml, and add a CHANGELOG entry that names the demand. observe.finding/1 still has no Java binding.
