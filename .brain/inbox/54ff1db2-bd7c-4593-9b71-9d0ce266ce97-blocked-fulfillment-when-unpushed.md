---
slug: blocked-fulfillment-when-unpushed
title: "Local-only release means demand is blocked, not done"
type: procedure
created: 2026-12-11
updated: 2026-12-11
provenance:
  runs: ["54ff1db2-bd7c-4593-9b71-9d0ce266ce97"]
  files: ["demands/fulfilled/"]
source: harvest
repeat_of: verify-release-tag-on-origin
---
A contracts release that exists only as a local commit and tag cannot be pinned by downstream repos from GitHub. Report the demand as `blocked` (not `done`) until `git push origin main <tag>` has been run and the install from the GitHub URL has been verified. Say in the report that the push is the remaining step, and raise a follow-up demand for the consumers' re-pin.
