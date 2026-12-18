---
slug: local-tag-not-published-until-ls-remote
title: "Verify release tags with git ls-remote, not local git tag"
type: gotcha
created: 2026-12-18
updated: 2026-12-18
provenance:
  runs: ["869b1d7b-b23c-4b90-bf6d-332a09c04d51"]
source: harvest
repeat_of: verify-release-tag-on-origin
---
A release criterion like 'Tagged and published' is not met by a local tag. A verifier found tag v0.87.0 present locally (pointing at e442610) but absent from origin: `git ls-remote --tags origin | grep <version>` returned nothing. The schema, bindings and tests can all pass (python tests/run_all.py, mvn test, npm ci plus tsc --noEmit) and the demand is still a fail or blocked on the owner, because pushing tags is the owner's step. Check ls-remote before judging a publish criterion, and do not push as a verifier. Planner-side behaviour named in a criterion, such as 'done at birth', cannot be checked in this repo.
