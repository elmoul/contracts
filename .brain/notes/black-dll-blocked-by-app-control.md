---
slug: black-dll-blocked-by-app-control
title: "black DLL blocked"
type: gotcha
status: active
created: 2027-01-01
updated: 2027-01-01
provenance:
  runs: []
---
Rerun generate once if blocked
On this Windows host, python tools/bindings/bindings.py generate can fail with ImportError 'Application Control policy has blocked this file' for a black .pyd, and check then reports 'N differ'. Seen once on 2026-12-31; a plain rerun of generate worked. Rerun once and do not work around the policy. If it persists, report the task blocked.
