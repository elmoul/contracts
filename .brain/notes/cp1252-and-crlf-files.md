---
slug: cp1252-and-crlf-files
title: "Mixed cp1252/CRLF/LF files"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-17
provenance:
  runs: ["890fb4cf-a5d5-4e7e-8835-412825494e5a", "bb647faa-70fb-453f-bda0-a389353ce321", "5e35dfa1-fc5c-4ecd-8361-bf0217f0b493", "f8278f8d-081c-4e3d-9b4f-5807ba34836a"]
  files: ["CHANGELOG.md", "gen/ts/index.ts"]
---
Mixed cp1252/CRLF/LF files
CHANGELOG.md and gen/ts/index.ts are cp1252 (utf-8 raises UnicodeDecodeError on byte 0x97). index.ts, schemas/app/descriptor.json, schemas/factory/release.record.json and schemas/youtrack/planner.plan-run.json are CRLF. Other gen/ts, dist and schema files vary.
Scripted edits: read in binary (or newline='') with the right encoding (latin-1/cp1252), detect the newline style per file by counting CRLF bytes, and convert BOTH old and new snippets to that style before asserting a match. An LF snippet on a CRLF file raises AssertionError or StopIteration and can leave a half-applied edit. Write back in binary with the original newline.
Bare LF, or a raw line break inside a JSON string value, gives mixed endings or 'Invalid control character': run json.load and git diff --numstat after every scripted edit to confirm only the intended lines changed. gen/ts/index.ts line 1 says v0.1.0, a stale comment.
Schema descriptions are echoed in TS/d.ts comments: take the text via json.load and grep gen/ts and dist. Git's 'LF will be replaced by CRLF' warning is harmless.
