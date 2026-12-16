---
demandId: conventions-20261216-contracts-owner-notice-java-binding
worker: contracts
date: 2026-12-16
status: done
shipped: ["v0.81.1 (local tag, not pushed)", "commit 6c1fd7c", "pinned worktree ../contracts-worktrees/v0.81.1", "gen/java/pom.xml execution owner-notice -> io.platform.contracts.observe.OwnerNotice", "OwnerNoticeContractsTest", "mvn 50 tests green", "python tests/run_all.py green"]
summaryRef: "commit 6c1fd7c: Java binding for owner.notice/1 (v0.81.1)"
---

# Fulfillment - Java binding for owner.notice/1 (v0.81.1)

State check first: `v0.81.0` was the latest tag (on origin) and `owner.notice` had Python and TypeScript bindings only, with no Java class, so nothing was already shipped.

## What shipped
- `gen/java/pom.xml`: a new jsonschema2pojo execution `owner-notice` generates `io.platform.contracts.observe.OwnerNotice` from `schemas/observe/owner.notice.json`, with the same settings as the other executions. `link` is a `java.net.URI` and `since` an `OffsetDateTime`. `Severity` and `State` are enums. No schema changed.
- `OwnerNoticeContractsTest` (3 tests): a `high`/`open` notice round-trips to identical JSON, a `normal`/`closed` notice with a null link round-trips, and an unknown property is refused (`UnrecognizedPropertyException`), as the schema is closed.
- Versions are 0.81.1 in the pom, package.json and pyproject. The TypeScript and Python bindings changed only in version. CHANGELOG `v0.81.1` names this demand.
- Checks: `mvn` shows 50 tests with 0 failures, and `python tests/run_all.py` passes. TypeScript was not rebuilt (version-only change).
- Tag `v0.81.1` and the pinned worktree `../contracts-worktrees/v0.81.1` exist locally.

## What the origin must know
- Nothing was pushed (D149, D144 5a). The owner must run `git push origin main v0.81.1`.
- Follow-up after the push, as the demand asks: a clean Maven install from the tag (fresh `.m2`) that resolves `io.platform.contracts.observe.OwnerNotice`. It was not run here because it needs the pushed tag. The same pushed tag also owes the D031 pip and npm clean installs.
- D043: this is an additive patch, so the origin demand ("close your consuming leg: re-pin and adopt") is owed once the tag is pushed, and no consumer demands are.
- `observe.finding/1` still has no Java binding; this demand did not ask for one.
