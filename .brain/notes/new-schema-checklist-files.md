---
slug: new-schema-checklist-files
title: "Adding a schema touches many files"
type: procedure
status: active
created: 2026-12-13
updated: 2026-12-13
provenance:
  runs: []
---
A new schema needs schema, 3 bindings, tests, changelog, worktree
Example: hexagon.commands in control-plane.
- schemas/<dir>/<name>.json
- Java: add a source path in gen/java/pom.xml
- TS: source, gen/ts/dist and gen/ts/index.ts export
- Python: module under gen/python/platform_contracts/<dir>/ plus its __init__.py
- Version bump in all three files (one-repo-wide-version)
- tests/validate_<name>.py wired into tests/run_all.py, fixtures under tests/fixtures/<name>/
- CHANGELOG entry
- Then follow release-checklist (tag, push, worktree, D031).
Run mvn -q test with an absolute pom path (exit 0 only; -q prints no summary).
