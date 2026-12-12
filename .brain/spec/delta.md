# Proposed spec delta: contracts

Spec `../platform-vault/spec-contracts.md`, drafted 2026-12-12 against `043ccddc1e9a` from 1 drift item(s) in `.brain/spec/drift.json`.
Contract-zone edits only; the vault session (or the app's next Factory task) applies them, the owner approves.

## 1. front matter: replace
Drift: fact-mismatch-a9f9d287
- ['D002', 'D007', 'D009', 'D010', 'D015', 'D022', 'D029']
+ ['D002', 'D007', 'D009', 'D010', 'D014', 'D015', 'D022', 'D023', 'D029', 'D031', 'D042', 'D043', 'D054', 'D115', 'D140', 'D143', 'D144', 'D145', 'D146', 'D157']
Reason: The front-matter decisions list is stale: the contract body and the spec cite D014, D023, D031, D042, D043, D054, D115, D140, D143, D144, D145, D146 and D157, and HEXAGON.md must list them. The front matter is not in the zone I was given, so the `before` value is the list as the drift item reports it. Whoever applies this should swap in the literal decisions line from HEXAGON.md and keep its existing key and format.
