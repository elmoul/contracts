---
slug: new-brain-schemas-have-no-java-binding
title: "Brain schemas skip Java binding"
type: fact
created: 2026-12-26
updated: 2026-12-26
provenance:
  runs: ["f9f06d82-4bdd-4cd7-b6e7-78de573ff594"]
  files: ["tests/run_all.py", "gen/java/pom.xml", "gen/ts/dist", "CHANGELOG.md"]
source: harvest
repeat_of: null
---
New agent-runner brain.* schemas (e.g. brain.task-lessons and brain.task-lessons-request, v0.98.0) get TypeScript and Python bindings, 24 examples under the examples tree, a tests/validate_*.py file registered in tests/run_all.py, and a CHANGELOG entry. They get no Java binding, because the other brain schemas have none. Don't add a pom execution unless the demand asks for one. The version bump touches gen/java/pom.xml, gen/python/pyproject.toml and gen/ts/package.json together. gen/ts/dist is committed, so rebuild it and commit the output.
