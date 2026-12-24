---
slug: cp1252-and-crlf-files
title: "cp1252/CRLF/LF files"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-24
provenance:
  runs: ["890fb4cf-a5d5-4e7e-8835-412825494e5a", "bb647faa-70fb-453f-bda0-a389353ce321", "5e35dfa1-fc5c-4ecd-8361-bf0217f0b493", "f8278f8d-081c-4e3d-9b4f-5807ba34836a", "81ed2bf3-3901-41e3-9ed5-36a87e8afd4b", "88be57b1-0ec2-4ea5-9324-9163b8f7b00f"]
  files: ["CHANGELOG.md", "gen/ts/index.ts"]
---
CHANGELOG is cp1252, not UTF-8
CHANGELOG.md and gen/ts/index.ts are cp1252 (utf-8 raises UnicodeDecodeError on byte 0x97). index.ts, schemas/app/descriptor.json, schemas/factory/release.record.json and schemas/youtrack/planner.plan-run.json are CRLF. Other gen/ts, dist and schema files vary.
Scripted edits, CHANGELOG included: read in binary (or latin-1 with newline=''), detect the newline style per file by counting CRLF bytes, and convert BOTH old and new snippets to it before asserting a match. An LF snippet on a CRLF file fails and can leave a half-applied edit. Write back with the original newline.
A raw line break inside a JSON string gives 'Invalid control character': run json.load and git diff --numstat after every scripted edit. gen/ts/index.ts line 1 says v0.1.0, a stale comment.
Schema descriptions are echoed in TS/d.ts comments: take the text via json.load and grep gen/ts and dist. Git's 'LF will be replaced by CRLF' warning is harmless.
