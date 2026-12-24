# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-24 against `f871be73cb68` from 5 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. 10: delete
Drift: code-vs-contract-2fd4a7f0
- | The app-studio schema family (`app.mission`, `app.task-plan`) | 2026-10-28 | D140, D146 | none |
Reason: The family's bindings are still committed and §8 lists its removal as planned for the next minor release, so it is not retired yet and the row should move to §10 only once the removal ships.
