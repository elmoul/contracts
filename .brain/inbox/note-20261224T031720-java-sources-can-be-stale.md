---
slug: java-sources-can-be-stale
title: "Java sources can be stale"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: []
source: session-close
repeat_of: null
---
After a schema edit, mvn test can keep the old generated POJOs under gen/java/target and still pass. Run mvn clean test, then grep the generated class for the new field.
