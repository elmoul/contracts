---
slug: cp1252-and-crlf-files
title: "cp1252/CRLF/LF files"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-27
provenance:
  runs: ["890fb4cf-a5d5-4e7e-8835-412825494e5a", "bb647faa-70fb-453f-bda0-a389353ce321", "5e35dfa1-fc5c-4ecd-8361-bf0217f0b493", "f8278f8d-081c-4e3d-9b4f-5807ba34836a", "81ed2bf3-3901-41e3-9ed5-36a87e8afd4b", "88be57b1-0ec2-4ea5-9324-9163b8f7b00f", "d1f59c1c-f54e-4c82-8c01-054fe46264ca"]
  files: ["CHANGELOG.md", "gen/ts/index.ts"]
---
Never read repo files as UTF-8
CHANGELOG.md and gen/ts/index.ts are cp1252: utf-8 fails on byte 0x97. This applies to read-only loops over gen/ts/*.ts too. Open in binary or cp1252.
index.ts, schemas/app/descriptor.json, factory/release.record.json and youtrack/planner.plan-run.json are CRLF; other files vary. For edits, detect each file's newline by counting CRLF bytes, convert both old and new snippets, assert the match, and write back the same newline.
A raw line break inside a JSON string gives 'Invalid control character': run json.load and git diff --numstat after a scripted edit. Git's LF/CRLF warning is harmless.
