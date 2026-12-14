---
slug: fulfillment-blocked-until-tag-pushed
title: "Without a push, fulfillment report must be status blocked"
type: gotcha
created: 2026-12-14
updated: 2026-12-14
provenance:
  runs: ["431f6976-ab10-4d23-bbf4-05338a7ef3d6"]
  files: ["demands/fulfilled/"]
  decisions: ["D031"]
source: harvest
repeat_of: null
---
The D031 clean-install acceptance needs the release tag on origin. An agent that cannot push must write the fulfillment report with `status: blocked`, not `done`, even if the demand asks for done. Hand the push and acceptance steps to the user: `git push origin main <tag>`, and also any earlier local-only tags, such as v0.76.0 when it was never pushed. Then run the clean-install acceptance from the pushed tag.
