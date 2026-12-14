---
id: contracts-20261214-youtrack-adopt-plan-run-dependency-check
date: 2026-12-14
from: contracts
to: [youtrack]
capability: "youtrack closes its consuming leg of dependencyCheck: re-pin contracts v0.77.0 and adopt the optional planner.plan-run dependencyCheck"
acceptance-criteria:
  - "youtrack re-pins contracts to v0.77.0 (tag is on origin) and vendors the updated planner.plan-run schema"
  - "The planner serves dependencyCheck {state, proposalId?, at, detail} on confirmed plan runs and the conformance test accepts it"
needs-owner: false
status: archived
---

# Demand - youtrack: re-pin v0.77.0 and adopt dependencyCheck

## What we need
The criteria above. This closes the origin leg of youtrack-20261214-contracts-plan-run-dependency-check.

## Why / what's blocked
contracts v0.77.0 adds the optional `dependencyCheck` object to `planner.plan-run` (state: pending, ok, proposed, applied, waiting-owner, failed; optional proposalId; at; detail). It is additive: absent means not confirmed yet. Rebuild the planner image only after the re-pin and vendoring.

## What we do once closed
Nothing further.

## Not in scope
The dependency check itself.
