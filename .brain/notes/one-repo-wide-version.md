---
slug: one-repo-wide-version
title: "One repo-wide version"
type: fact
status: active
created: 2026-10-27
updated: 2026-12-23
provenance:
  runs: []
  files: ["gen/java/pom.xml", "gen/ts/package.json", "gen/python/pyproject.toml", "README.md"]
---
Three files; check git tag
gen/java/pom.xml, gen/ts/package.json and gen/python/pyproject.toml carry one version for every schema and must agree. HEXAGON.md and spec-contracts.md claim per-contract versioning; the files win.
Run git tag before stamping: a partial tree once stamped 0.33.0, already tagged. A demand's 'vX or later' never allows reusing a tag. An additive change is a minor bump. A removal, rename or new required field is major (README.md).
