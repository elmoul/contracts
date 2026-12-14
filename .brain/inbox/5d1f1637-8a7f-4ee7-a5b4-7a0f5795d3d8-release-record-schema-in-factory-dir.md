---
slug: release-record-schema-in-factory-dir
title: "release.record schema lives under schemas/factory/"
type: fact
created: 2026-12-14
updated: 2026-12-14
provenance:
  runs: ["5d1f1637-8a7f-4ee7-a5b4-7a0f5795d3d8"]
  files: ["schemas/factory/release.record.json"]
source: harvest
repeat_of: null
---
The release.record/1 schema is schemas/factory/release.record.json, not under a schemas/release/ directory. When copying releaseId, tag or toRevision constraints into another schema, such as the owner-release ref in delivery.sync-request, take the patterns from that file.
