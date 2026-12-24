---
slug: maven-stale-generated-java-needs-clean
title: "Use mvn clean after schema change"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["81ed2bf3-3901-41e3-9ed5-36a87e8afd4b"]
  files: ["gen/java/pom.xml", "gen/java/target"]
source: harvest
repeat_of: null
---
After changing a schema, gen/java/target/generated-sources can keep stale jsonschema2pojo classes, so `mvn test` can pass without the new field being generated. Run `mvn clean test` (with an absolute pom path) after any schema change and check that the generated class has the new getter. Adding an optional property also adds a parameter to the all-argument constructor, so direct callers of that constructor need updating when they re-pin.
