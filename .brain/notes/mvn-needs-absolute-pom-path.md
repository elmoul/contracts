---
slug: mvn-needs-absolute-pom-path
title: "mvn clean, absolute pom"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-24
provenance:
  runs: ["81ed2bf3-3901-41e3-9ed5-36a87e8afd4b", "40f59f6c-13f6-4cc7-8816-c2146a0a567d"]
  files: ["gen/java/pom.xml"]
---
mvn clean test, absolute pom
From the repo root: mvn -f $PWD/gen/java/pom.xml clean test | grep 'Tests run'
Without clean, stale POJOs under gen/java/target can pass without the new field: grep the generated class for it. With a relative pom and the wrong cwd, mvn exits 1 running no test. Start compound commands with cd <repo-root> &&, as tests/ and gen/ paths are relative. A new optional property also changes the all-args constructor.
