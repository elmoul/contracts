---
id: contracts-20261224-conventions-adopt-client-run-people-and-issue-shapes
date: 2026-12-24
from: contracts
to: [conventions]
capability: "conventions closes its consuming leg of contracts v0.94.0 (client runs, people, issues): the consumer demands pin it, and factory runs on it before agent-runner and youtrack send the new fields"
acceptance-criteria:
  - "The consumer demands of this chain name contracts v0.94.0 as their pin, once the owner has pushed the v0.94.0 tag"
  - "The running factory is on v0.94.0 before the running agent-runner writes `preparation` or `limit`: today the agent-runner demand comes before the factory demand, and factory validates every run record strictly"
  - "The running factory is on v0.94.0 before youtrack sends `clientIssue`: today the youtrack demand does not wait for factory"
  - "The running factory is on v0.94.0 before control-plane serves `people` (already ordered so)"
needs-owner: false
status: archived
after: [conventions-20261224-contracts-client-run-people-and-issue-shapes]
---

# Demand - conventions: adopt contracts v0.94.0 (client runs, people and issues)

## What we need
The criteria above. This is the origin leg of conventions-20261224-contracts-client-run-people-and-issue-shapes (D043). The release is additive, so only the origin gets a demand.

## Why / what's blocked
All the changed schemas are closed, so a reader on an older pin refuses a document that carries a new field. factory validates run records with the generated `RunnerRunRecord` and reads tasks with `DeliveryIssue`; on v0.93.0 both refuse the new fields. Either the demands are reordered, or the services are rebuilt in the right order: factory first.

The tag is local until the owner pushes it.

## What we do once closed
Nothing further.

## Not in scope
The consumers' implementations.
