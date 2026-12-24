---
slug: d031-acceptance-per-language
title: "D031 install acceptance"
type: procedure
status: active
created: 2026-10-27
updated: 2026-12-24
provenance:
  runs: []
  files: [".github/workflows/verify.yml", "gen/java/pom.xml", "gen/ts/package.json", "gen/python/pyproject.toml"]
  decisions: ["D031", "D042"]
---
Install the tag per language
Before calling a release done, install it from scratch (D031).
- Python: fresh venv, pip install 'platform-contracts @ git+https://github.com/elmoul/contracts.git@vX.Y.Z#subdirectory=gen/python'.
- TypeScript: stock npm cannot install @platform/contracts from the git URL (DEPLOYMENT.md). Use the tag worktree (or a clone of the tag), add a file: dependency on its gen/ts in a scratch project, install typescript locally, run strict tsc and confirm the new type resolves.
- Java: from the tag worktree, mvn install with a fresh -Dmaven.repo.local, then build against io.platform:contracts:X.Y.Z.
Java is the easiest to skip, and the only proof that a pom bump installs. To validate schemas from a fresh clone, give the registry the https://platform/contracts/delivery/<file> aliases that the repo's registry() uses, or refs fail as Unresolvable. CI also runs a clean-install job on a tag push.
