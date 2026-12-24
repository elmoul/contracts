---
slug: inspect-tree-before-starting
title: "Check prior attempt work"
type: procedure
status: active
created: 2026-10-27
updated: 2026-12-24
provenance:
  runs: []
---
git status first: prior work
A failed earlier dispatch may have left sound uncommitted work. On the ci-runner demand of 2026-09-27, two earlier attempts made no commits, but one left schemas and tests in the working tree that passed every validator. Reviewing and finishing that was faster than starting over.
