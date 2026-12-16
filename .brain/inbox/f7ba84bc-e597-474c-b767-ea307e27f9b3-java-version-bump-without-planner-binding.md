---
slug: java-version-bump-without-planner-binding
title: "Java gets a version bump only when a schema has no Java binding"
type: fact
created: 2026-12-16
updated: 2026-12-16
provenance:
  runs: ["f7ba84bc-e597-474c-b767-ea307e27f9b3"]
  files: ["gen/java/pom.xml", "gen/python/pyproject.toml", "gen/ts/package.json"]
source: harvest
repeat_of: null
---
Some schemas (e.g. youtrack/planner.plan-run and planner.plan-summary) have no Java class. For a release touching only those, bump gen/java/pom.xml to the new repo-wide version with no code change. Still run mvn with an absolute pom path to confirm the tests pass. Also bump gen/python/pyproject.toml and gen/ts/package.json, and hand-edit gen/ts/dist/*.d.ts alongside the .ts sources.
