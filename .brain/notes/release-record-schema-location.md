---
slug: release-record-schema-location
title: "release.record location"
type: fact
status: active
created: 2026-12-14
updated: 2026-12-14
provenance:
  runs: ["5d1f1637-8a7f-4ee7-a5b4-7a0f5795d3d8"]
---
release.record is in factory/
The release.record/1 schema is schemas/factory/release.record.json, not under a schemas/release/ directory. When copying releaseId, tag or toRevision constraints into another schema (e.g. the owner-release ref in delivery.sync-request), take the patterns from that file.
