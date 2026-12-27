---
slug: new-schema-checklist-files
title: "New schema file list"
type: procedure
status: active
created: 2026-12-13
updated: 2026-12-27
provenance:
  runs: []
---
New schema: all the parts
Example: hexagon.commands in control-plane.
- schemas/<dir>/<name>.json
- Java: add a source path in gen/java/pom.xml
- TS and Python: python tools/bindings/bindings.py generate, then check (manifest.json holds per-file options); confirm the gen/ts/index.ts export and the package __init__.py import
- Version bump in all three files (one-repo-wide-version)
- tests/validate_<name>.py wired into tests/run_all.py, fixtures under tests/fixtures/<name>/
- CHANGELOG entry
- Then follow release-checklist (tag, push, worktree, D031).
Run mvn -q test with an absolute pom path (exit 0 only; -q prints no summary).
