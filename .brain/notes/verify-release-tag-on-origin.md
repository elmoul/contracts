---
slug: verify-release-tag-on-origin
title: "Release means on origin"
type: gotcha
status: retired
created: 2026-10-27
updated: 2026-12-28
provenance:
  runs: ["49f5fe28-87f1-4ac2-bdd5-d92426451a0f", "c7fa4172-5bdd-464f-a98e-8ad27fe505bc", "f961eb35-4c57-45a4-a640-363062ebf55d", "54ff1db2-bd7c-4593-9b71-9d0ce266ce97"]
---
Tag released only once on origin
Consumers pin the GitHub tag (D031). Push with git push origin main vX.Y.Z, then confirm git ls-remote --tags origin | grep vX.Y.Z and that git ls-remote origin main matches HEAD. A local tag proves nothing: v0.87.0 once existed locally but not on origin. If you cannot push, report the demand blocked, not done, and say the push is the remaining step. Quote the ls-remote output when you mark it done.
A verifier checks ls-remote before judging a 'tagged and published' criterion and does not push; pushing is the owner's step. Before tagging, compare git tag with git ls-remote --tags origin: a prior release may exist only locally. Push it in the same git push; do not re-point it.

Retired 2026-12-28: a rule of conventions says it now, `release-tag-seen-on-the-remote`. The rest of it: in `release-checklist`.
