---
slug: cp1252-and-crlf-files
title: "CHANGELOG.md and gen/ts/index.ts are not valid UTF-8"
type: gotcha
created: 2026-12-27
updated: 2026-12-27
provenance:
  runs: ["d1f59c1c-f54e-4c82-8c01-054fe46264ca"]
  files: ["CHANGELOG.md", "gen/ts/index.ts"]
source: harvest
repeat_of: cp1252-and-crlf-files
repeat_kind: mistake-again
---
Scripts that read repo files as UTF-8 fail on byte 0x97 (a cp1252 dash). In run d1f59c1c this happened twice: once reading every gen/ts/*.ts file (the script then skipped index.ts), and again editing CHANGELOG.md. Read and write those files as cp1252 or as bytes, and keep their existing line endings.
