---
slug: release-checklist
title: "Cut a contracts release"
type: procedure
status: active
created: 2026-10-27
updated: 2026-12-24
provenance:
  runs: ["c7fa4172-5bdd-464f-a98e-8ad27fe505bc", "49f5fe28-87f1-4ac2-bdd5-d92426451a0f", "1f9dc928-d6a2-40f1-835f-2899a06a93e6"]
  files: ["CHANGELOG.md", "gen/java/pom.xml", "gen/ts/package.json", "gen/python/pyproject.toml", "demands"]
  decisions: ["D031", "D042", "D043", "D014"]
---
Release order to demands
Versions, CHANGELOG, tag, push, worktree, D031, D043.
1. Run git tag for the next free version. Bump gen/java/pom.xml, gen/ts/package.json and gen/python/pyproject.toml together.
2. Regenerate bindings (a small additive field may be hand-edited in gen/ts/<name>.ts, dist/<name>.d.ts and the Python module). Run python tests/run_all.py plus the Java and TS checks. Add the CHANGELOG.md entry (cp1252).
3. Commit, tag vX.Y.Z, git push origin main vX.Y.Z. Check per verify-release-tag-on-origin.
4. git worktree add --detach ../contracts-worktrees/vX.Y.Z vX.Y.Z, then git worktree list. Earlier tags can lack one (v0.90.0 did): add missing ones. Check gen/ts/dist has the additions and a copy of gen/ts installs into an empty project.
5. Run d031-acceptance-per-language on the pushed tag.
6. Raise D043 demands as one standalone commit on main and push. Origin always; consumers only on a breaking release, from control-plane GET /registry (D014).
Not done until step 6 is pushed. If you cannot push, report blocked.
