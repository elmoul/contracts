---
slug: d031-acceptance-per-language
title: "Run the D031 clean-install acceptance in all three languages"
type: procedure
status: active
created: 2026-10-27
updated: 2026-12-15
provenance:
  runs: []
  files: [".github/workflows/verify.yml", "gen/java/pom.xml", "gen/ts/package.json", "gen/python/pyproject.toml"]
  decisions: ["D031", "D042"]
---
Before calling a release done, install the tag from scratch in each language (D031).
- Python: in a fresh venv, pip install 'platform-contracts @ git+https://github.com/elmoul/contracts.git@vX.Y.Z#subdirectory=gen/python'.
- TypeScript: stock npm cannot install @platform/contracts from the git URL (DEPLOYMENT.md). Use the tag worktree (or clone the tag into an empty dir), add a file: dependency on its gen/ts in a scratch project, install typescript locally, run strict tsc and confirm the new type resolves.
- Java: from the tag worktree, mvn install with a fresh -Dmaven.repo.local, then build against io.platform:contracts:X.Y.Z.
Java is the easiest to skip, and the only proof that a pom bump installs. To validate schemas from a fresh clone, give the registry the https://platform/contracts/delivery/<file> aliases the repo's own registry() uses, or refs fail as Unresolvable. CI also runs a clean-install job on a tag push.
