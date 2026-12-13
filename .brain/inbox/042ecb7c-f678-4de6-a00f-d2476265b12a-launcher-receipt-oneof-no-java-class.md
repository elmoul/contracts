---
slug: launcher-receipt-oneof-no-java-class
title: "Top-level oneOf schemas get no Java class"
type: gotcha
created: 2026-12-13
updated: 2026-12-13
provenance:
  runs: ["042ecb7c-f678-4de6-a00f-d2476265b12a"]
  files: ["schemas/launcher/publication-receipt.json", "gen/java/pom.xml"]
source: harvest
repeat_of: null
---
jsonschema2pojo generates nothing for a schema whose top level is a oneOf (for example schemas/launcher/publication-receipt.json). The TypeScript and Python bindings are generated, but there is no Java class. If a demand asks for a Java binding of such a schema, say in the report that it is missing, or restructure the schema. Do not look for the missing class as a codegen bug.
