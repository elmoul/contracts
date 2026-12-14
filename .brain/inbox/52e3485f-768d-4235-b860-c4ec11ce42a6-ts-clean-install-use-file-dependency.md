---
slug: ts-clean-install-use-file-dependency
title: "D031 TS acceptance: clone the tag and install as file: dependency"
type: procedure
created: 2026-12-14
updated: 2026-12-14
provenance:
  runs: ["52e3485f-768d-4235-b860-c4ec11ce42a6"]
  files: ["DEPLOYMENT.md"]
  decisions: ["D031"]
source: harvest
repeat_of: d031-acceptance-per-language
---
Stock npm cannot install @platform/contracts from this repo's git URL (see DEPLOYMENT.md). For the TypeScript D031 clean-install acceptance, clone the release tag into an empty directory, then in a new project add it as a `file:` dependency and run strict tsc to confirm the new type (e.g. DeliveryReleaseRef) resolves from @platform/contracts. Python uses pip install git+...@vX.Y.Z#subdirectory=gen/python in a fresh venv.
