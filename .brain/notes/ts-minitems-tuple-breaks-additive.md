---
slug: ts-minitems-tuple-breaks-additive
title: "minItems makes TS tuple"
type: gotcha
status: active
created: 2026-12-27
updated: 2026-12-27
provenance:
  runs: ["a663088e-d83d-4ce3-ab68-d6ad90ee4327"]
---
minItems 1 breaks TS consumers
minItems:1 on an array (e.g. brain.task-lessons why) makes json-schema-to-typescript emit [T, ...T[]] instead of T[]. Consumers building it from plain arrays (agent-runner taskLessons.ts) get TS2322 after re-pinning, so the release is not additive for TypeScript even if validation is.
Before calling a release additive, diff gen/ts/*.ts and dist/*.d.ts against the previous tag for changed property types, and compile the consumer's expression against old and new bindings. Fix: drop minItems or restore the plain array type, then regenerate.
