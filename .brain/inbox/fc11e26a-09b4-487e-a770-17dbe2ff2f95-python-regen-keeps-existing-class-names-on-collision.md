---
slug: python-regen-keeps-existing-class-names-on-collision
title: "Name new nested classes to avoid renaming existing Python classes"
type: gotcha
created: 2026-12-14
updated: 2026-12-14
provenance:
  runs: ["fc11e26a-09b4-487e-a770-17dbe2ff2f95"]
  files: ["gen/python/platform_contracts/app/descriptor.py"]
source: harvest
repeat_of: python-regen-renames-enums
---
When a schema adds a nested object whose title collides with an existing generated class (e.g. a new release 'deploy' block vs the existing Deploy in app/descriptor.py), datamodel-codegen renames the established class. Give the new block a distinct title (ReleaseDeploy) so existing public class names stay stable. Check the git diff of gen/python/platform_contracts/app/descriptor.py for renamed classes after every regen.
