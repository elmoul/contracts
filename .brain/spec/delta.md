# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-25 against `7cc613d995ac` from 4 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. front matter: replace
Drift: fact-mismatch-c0b9a9e6
- ['D002', 'D007', 'D009', 'D010', 'D015', 'D022', 'D029']
+ ['D002', 'D007', 'D009', 'D010', 'D014', 'D015', 'D022', 'D023', 'D029', 'D031', 'D042', 'D043', 'D054', 'D115', 'D140', 'D143', 'D144', 'D145', 'D146', 'D157', 'D167']
Reason: The front-matter decision list must match the decisions the spec cites; the contract body already relies on D014, D023, D031, D042, D043, D054, D115, D140, D143-D146 and D157, and the spec also lists D167. The `before` text is taken from the drift summary because the front matter is not in the zone shown.

## 2. 8. Planned, not built: replace
Drift: planned-now-built-319fab88
- | Java bindings for the brain, delivery, factory, YouTrack-planner and runner dispatch, reservation and run-record families | D015 | a Java producer or consumer appearing |
+ | Java bindings for the brain, delivery, factory and runner dispatch, reservation and run-record families | D015 | a Java producer or consumer appearing |
Reason: v0.96.0 added the Java package for the planner client-issues schemas, so the YouTrack-planner family is no longer unbuilt.

## 3. 10. Retired: delete
Drift: code-vs-contract-f6860468
- | The app-studio schema family (`app.mission`, `app.task-plan`) | 2026-10-28 | D140, D146 | none |
Reason: The app-studio bindings are still committed and Section 8 schedules their removal for the next minor release, so the family cannot be listed as retired until it is removed.
