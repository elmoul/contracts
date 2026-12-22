---
demandId: "conventions-20261222-contracts-phase7-provider-accounts-and-setup-receipts"
worker: "contracts"
date: "2026-12-22"
status: "done"
shipped:
  - "schemas/launcher/provider-account.json (launcher.provider-account/1)"
  - "schemas/launcher/setup-receipt.json (launcher.setup-receipt/1): one envelope for the plan and receipt of dns-records, vercel-project, github-secrets and vps-app-setup"
  - "Bindings: Java io.platform.contracts.launchersetup; TypeScript LauncherProviderAccount and LauncherSetupReceipt (dist rebuilt); Python platform_contracts.launcher.provider_account and setup_receipt"
  - "tests/validate_launcher_setup.py and tests/fixtures/launcher-setup/, wired into tests/run_all.py"
  - "CHANGELOG v0.90.0 (minor, additive); Java, TypeScript and Python at 0.90.0; commit 29ba0fc, local only, no tag, not pushed"
---
Checked first: no schema, binding or branch for these shapes existed.

**Version:** v0.90.0, a minor release: two new schemas, nothing existing changes.

**Verified locally**
- `python tests/run_all.py`: all validators passed.
- `mvn -f <absolute path>/gen/java/pom.xml test`: 50 tests, 0 failures.
- TypeScript: `npm run build` and `tsc --noEmit --strict` passed.
- Not run: the D031 clean install from a tagged URL, because there is no tag. Run it when you tag.

**Choices to check before tagging** (the first two go beyond the demand's field list)
1. Every step has a required `secret` flag. Without it the schema cannot tell a secret step from a plain one, so it could not refuse a value.
2. A step may carry `ownerStep` {instruction, link}. The launcher, factory and dashboard Phase 7 demands all require owner steps with links, and the shapes are closed.
3. The receipt has no command key, start time or exit code, because the demand listed none. The launcher's keyed replay must keep the key outside this document; if it must be inside, that is a new demand.
4. `code` is a slug and no list of codes is fixed. `action`, `what` and non-secret `result` are not enumerated either; the launcher defines them.
5. On `dns-records`, targets must be host names without underscores or wildcards, so a provider verification record such as `_vercel.<domain>` cannot be a target. It would have to be an owner step on the app's host name, or a later change.

**Limits of the "no secret value" guarantee**
- Every object is closed, secret files are absolute paths, and a secret step allows only a name and `set` or `kept`. The tests prove these.
- A schema cannot inspect free text. `lastTest.line`, `reason`, plain-step `current`, `wanted` and `result`, and `ownerStep` text are bounded to one line, but the launcher must scrub them.
- "Only the app's own hostnames" is the launcher's rule; the schema checks only the host name shape.
- The generated TypeScript, Python and Java types do not enforce the `if`/`then` rules. Validate against the schema.

**Noticed, not changed:** a fresh `npm run build` rewrites the whitespace of a few committed `gen/ts/dist` files from earlier releases (planner and delivery). I reverted those.

**For the owner:** push, tag `v0.90.0`, add the pinned worktree and raise the D043 origin demand; then the launcher demand can re-pin.
