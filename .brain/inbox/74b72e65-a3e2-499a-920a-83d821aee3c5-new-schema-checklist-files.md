---
slug: new-schema-checklist-files
title: "Adding a schema touches schema, 3 bindings, tests, changelog, worktree"
type: procedure
created: 2026-12-12
updated: 2026-12-12
provenance:
  runs: ["74b72e65-a3e2-499a-920a-83d821aee3c5"]
  files: ["schemas/control-plane/hexagon.commands.json", "gen/java/pom.xml", "tests/run_all.py"]
  decisions: ["D031"]
source: harvest
repeat_of: null
---
Adding a new control-plane schema (e.g. hexagon.commands) needs: schemas/control-plane/<name>.json; Java binding via an added source path in gen/java/pom.xml; TypeScript source plus gen/ts/dist and gen/ts/index.ts export; Python module under gen/python/platform_contracts/control_plane/ plus its __init__.py; version bump in pom, package.json and pyproject.toml (one repo-wide version); a tests/validate_<name>.py wired into tests/run_all.py with valid/invalid fixtures under tests/fixtures/<name>/; a CHANGELOG entry; and the pinned worktree ../contracts-worktrees/vX.Y.Z. Run `mvn -q test` with an absolute pom path (exit 0 only, -q prints no summary). Push main and the tag, then run the D031 acceptance.
