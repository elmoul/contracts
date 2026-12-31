---
slug: black-dll-blocked-by-app-control
title: "black DLL blocked by App Control"
type: gotcha
created: 2026-12-31
updated: 2026-12-31
provenance:
  runs: []
source: session-close
repeat_of: null
---
On this host bindings.py generate can fail with ImportError 'Application Control policy has blocked this file' for a black .pyd, leaving 'N differ' on check. Seen once on 2026-12-31; a plain rerun of generate worked. Rerun once; do not work around the policy. If it persists, report blocked.
