# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-27 against `8028a5824d72` from 5 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. 4: replace
Drift: code-vs-contract-af45a2cd
- | Conventions and spec | `conventions.rule`, `.finding`, `.repo-result`, `.run`, `.candidate`, `.conflict`; `spec.status`, `spec.drift-item` | control-plane | agent-runner, brain-toolkit, dashboard | D144 |
+ | Conventions and spec | `conventions.rule`, `.finding`, `.repo-result`, `.run`, `.candidate`, `.conflict`, `.shelf-lesson`; `spec.status`, `spec.drift-item` | control-plane | agent-runner, brain-toolkit, dashboard | D144 |
Reason: v0.100.0 added `conventions.shelf-lesson`, which the list of conventions contract ids omits.

## 2. 4: add
Drift: code-vs-contract-11435d79
+ | Observe | observe finding, owner notice | not recorded | not recorded | none recorded |
Reason: Add this row to the interface table, above the Stage row, because the repo carries an observe family that the table does not list; its producer, consumers and decision are not given in the drift item.
