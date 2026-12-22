---
slug: launcher-phase7-demands-live-in-owner-repo
title: "Phase 7 demands are in each repo's demands/ dir, not platform-vault"
type: fact
created: 2026-12-22
updated: 2026-12-22
provenance:
  runs: ["6236db08-66e5-4680-8f11-2a1091661a16"]
source: harvest
repeat_of: null
---
Demand files for a task sit in <repo>/demands/ (for example conventions/demands/ and launcher/demands/) in the platform workspace. They are not in platform-vault/demands/. A cat on platform-vault/demands/*phase7*.md fails with no such file. Run ls <repo>/demands or grep -rl <slug> */demands from the platform root to find them.
