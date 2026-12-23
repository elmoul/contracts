---
slug: every-release-tag-needs-pinned-worktree
title: "Every tag needs a worktree"
type: procedure
created: 2026-12-23
updated: 2026-12-23
provenance:
  runs: ["1f9dc928-d6a2-40f1-835f-2899a06a93e6"]
source: harvest
repeat_of: release-checklist
---
Consumers install from sibling worktrees at ../contracts-worktrees/vX.Y.Z, detached at the tag, with gen/ts present. The release checklist requires one per tag, but earlier tags can be missing them (v0.90.0 had none when v0.91.0 was demanded). When fulfilling a worktree demand, check the previous tags too and add any missing ones. Verify that the tag on origin matches the local tag, that gen/ts/dist has the new additions, and that a copy of gen/ts installs into an empty project.
