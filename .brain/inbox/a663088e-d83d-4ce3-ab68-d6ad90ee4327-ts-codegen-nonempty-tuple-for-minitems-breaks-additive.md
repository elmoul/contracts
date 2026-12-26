---
slug: ts-codegen-nonempty-tuple-for-minitems-breaks-additive
title: "minItems 1 makes TS tuple type"
type: gotcha
created: 2026-12-26
updated: 2026-12-26
provenance:
  runs: ["a663088e-d83d-4ce3-ab68-d6ad90ee4327"]
  files: ["gen/ts/brain-task-lessons.ts", "schemas/agent-runner/brain.task-lessons.json"]
source: harvest
repeat_of: null
---
Adding or changing minItems:1 on an array property (e.g. brain.task-lessons `why`) makes json-schema-to-typescript emit a non-empty tuple `[T, ...T[]]` instead of `T[]`. Consumers that build the field from plain arrays (agent-runner taskLessons.ts: `why: [...why, ...pinned]`) then fail with TS2322 after re-pinning, so the release is NOT additive for TypeScript even if schema validation is. Before calling a release additive, diff gen/ts/*.ts and gen/ts/dist/*.d.ts against the previous tag for changed property types, and compile a probe expression of the consumer against old and new bindings. Fix: drop minItems from the schema or restore the plain array type, then rebuild dist.
