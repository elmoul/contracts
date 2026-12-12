---
id: contracts-20261212-conventions-adopt-verification-shapes
date: 2026-12-12
from: contracts
to: [conventions]
capability: "conventions closes its consuming leg of the verification shapes: contracts v0.73.0 is pushed and adopted by the consumers named in the demand"
acceptance-criteria:
  - "The owner has pushed main and tag v0.73.0 of contracts, and git ls-remote --tags origin shows v0.73.0"
  - "The D031 clean install from the GitHub URL of v0.73.0 passes in Python, TypeScript and Java (only the local-tag install was run before the push)"
  - "The consumers named in conventions-20261212-contracts-verification-shapes (agent-runner, launcher, note-taker, then factory and dashboard) re-pin to v0.73.0 and adopt: agent-runner serves verification.request and verification.result, launcher answers checks.read-result, note-taker declares commands.test"
needs-owner: true
status: archived
---

# Demand - conventions: adopt the verification shapes

## What we need
The criteria above. `needs-owner` is true because the push is the owner's.

## Why / what's blocked
v0.73.0 adds the test receipt, verification record, request and result schemas (agent-runner), the launcher's checks-read answer, and `commands.testTimeoutMs` with the meaning of `commands.test` in `app.descriptor`. The release is additive: no consumer must move, and none is affected until it re-pins (D031). Three choices a consumer should know: a finding `id` is the SHA-256 of file, rule and summary joined by line feeds; `delivery.evidence` carries the receipt (stage `tests`) and the record (stage `quality`) by reference, not embedded; `commands.testTimeoutMs` defaults to 600000.

## What we do once closed
Nothing further.

## Not in scope
Any consumer change, which each consumer's own demand covers.
