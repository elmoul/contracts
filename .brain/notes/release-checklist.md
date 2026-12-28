---
slug: release-checklist
title: "Cut a contracts release"
type: procedure
status: active
created: 2026-10-27
updated: 2026-12-28
provenance:
  runs: ["c7fa4172-5bdd-464f-a98e-8ad27fe505bc", "49f5fe28-87f1-4ac2-bdd5-d92426451a0f", "1f9dc928-d6a2-40f1-835f-2899a06a93e6", "f961eb35-4c57-45a4-a640-363062ebf55d", "54ff1db2-bd7c-4593-9b71-9d0ce266ce97", "54d1d891-b64b-4b24-aa39-8e9d2fd3ba21"]
  files: ["CHANGELOG.md", "gen/java/pom.xml", "gen/ts/package.json", "gen/python/pyproject.toml", "demands"]
  decisions: ["D031", "D042", "D043", "D014"]
---
Release order to demands
1. Compare git tag with git ls-remote --tags origin and take the next free version. An earlier tag that is only local goes in the same push; do not re-point it. Bump gen/java/pom.xml, gen/ts/package.json and gen/python/pyproject.toml together.
2. tools/bindings/bindings.py generate, then check. Run python tests/run_all.py and the Java and TS checks. Add the CHANGELOG.md entry (cp1252).
3. Commit, tag vX.Y.Z, git push origin main vX.Y.Z. Confirm git ls-remote origin main matches HEAD and quote the ls-remote output when marking done. A verifier checks but does not push: that is the owner's step.
4. From the repo root: git worktree add --detach ../contracts-worktrees/vX.Y.Z vX.Y.Z, before consumer re-pin demands start (TS consumers such as agent-runner install from it). Check git worktree list and add any missing earlier ones. Check gen/ts/dist has the additions and a copy of gen/ts installs into an empty project.
5. Run d031-acceptance-per-language on the pushed tag.
6. Raise D043 demands as one standalone commit on main and push. Origin always; consumers only on a breaking release, from control-plane GET /registry (D014).
Not done until step 6 is pushed.
