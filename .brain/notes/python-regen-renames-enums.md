---
slug: python-regen-renames-enums
title: "Regen renames enums"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-27
provenance:
  runs: ["fc11e26a-09b4-487e-a770-17dbe2ff2f95"]
  files: ["gen/python", "schemas/state-feed/state.event.json"]
---
Diff regen for renamed classes
datamodel-codegen numbers clashing inline enum names in definition order, so a new inline enum can rename public classes (TaskWorkspaceState -> State1, Status1..N), making an additive release breaking. Give new enums a named $defs entry and $ref it. A new nested object whose title collides with an existing class (a release 'deploy' block vs Deploy in app/descriptor.py) does the same: give it a distinct title (ReleaseDeploy). Fix it in the schema or in tools/bindings/manifest.json options, not by editing generated files.
