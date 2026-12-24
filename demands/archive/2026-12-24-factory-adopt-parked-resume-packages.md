---
id: contracts-20261224-factory-adopt-parked-resume-packages
date: 2026-12-24
from: contracts
to: [factory]
capability: "factory closes its consuming leg of dispatch.packages on a resume: re-pin contracts v0.95.1 and remove the workaround"
acceptance-criteria:
  - "factory pins contracts v0.95.1, once the owner has pushed the v0.95.1 tag"
  - "factory puts `packages` into the parked resume request before it checks it with the binding, and the workaround in `src/factory/task_parking.py` is removed"
needs-owner: false
status: archived
after: [factory-20261224-contracts-parked-resume-binding-lacks-packages]
---

# Demand - factory: adopt contracts v0.95.1 (packages on a parked resume)

## What we need
The criteria above. This is the origin leg of factory-20261224-contracts-parked-resume-binding-lacks-packages (D043). The release is a fix, so only the origin gets a demand.

## Why / what's blocked
Nothing is blocked. contracts v0.95.1 adds `packages` to the `Dispatch` of the Python `parked.resume-request` binding. The tag is local until the owner pushes it.

## What we do once closed
Nothing further.

## Not in scope
Schema changes; the factory implementation.
