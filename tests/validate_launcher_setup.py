"""
Schema-level validation for the Phase 7 launcher shapes (demand
conventions-20261222-contracts-phase7-provider-accounts-and-setup-receipts): provider-account and
setup-receipt under schemas/launcher/.

Fixtures (also the examples): tests/fixtures/launcher-setup/<schema>/valid-*.json must pass and
invalid-*.json must be rejected. Valid fixtures also round-trip through the Python bindings. Beyond the
fixtures it proves that no object accepts an unknown field, that no path field accepts a value-shaped
string, and that a secret step cannot carry a value.
Run: python tests/validate_launcher_setup.py
"""
import copy
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures" / "launcher-setup"
SCHEMAS = ROOT / "schemas" / "launcher"
sys.path.insert(0, str(ROOT / "gen" / "python"))

GROUPS = ["provider-account", "setup-receipt"]
COMMANDS = ["dns-records", "vercel-project", "github-secrets", "vps-app-setup", "error-reports", "production-takedown"]
PATH_FIELDS = ["tokenFile", "apiKeyFile", "secretKeyFile", "registryTokenFile", "sshKey"]

# Obviously fake, built at run time so no secret scanner reads this file as holding one.
VALUE_SHAPED = [
    "x" * 40,
    "pk1_" + "0" * 40,
    "ghp_" + "0" * 36,
    "-----BEGIN " + "OPENSSH PRIVATE KEY-----",
    "/etc/key\nsecond-line-of-a-value",
]
UNKNOWN_FIELDS = ["token", "apiKey", "secretKey", "password", "passphrase", "privateKey", "value", "secretValue"]


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def objects(node, path=()):
    """Every object inside a document, as (path, object)."""
    if isinstance(node, dict):
        yield path, node
        for key, val in node.items():
            yield from objects(val, path + (key,))
    elif isinstance(node, list):
        for i, val in enumerate(node):
            yield from objects(val, path + (i,))


def at(doc, path):
    for part in path:
        doc = doc[part]
    return doc


def main():
    failures = 0
    validators, valid_docs = {}, {}
    for group in GROUPS:
        schema = load(SCHEMAS / f"{group}.json")
        Draft202012Validator.check_schema(schema)
        validators[group] = Draft202012Validator(schema, format_checker=FormatChecker())
        assert "No secret value ever appears" in schema["description"], group

        files = sorted((FIXTURES / group).glob("*.json"))
        assert any(f.name.startswith("valid-") for f in files) and any(f.name.startswith("invalid-") for f in files), group
        valid_docs[group] = {}
        for f in files:
            assert f.name.startswith(("valid-", "invalid-")), f.name
            doc = load(f)
            errs = list(validators[group].iter_errors(doc))
            if f.name.startswith("valid-"):
                valid_docs[group][f.name] = doc
                if errs:
                    failures += 1
                    print(f"FAIL  {group}/{f.name}: expected valid, got {[e.message[:90] for e in errs]}")
                else:
                    print(f"PASS  {group}/{f.name}")
            elif not errs:
                failures += 1
                print(f"FAIL  {group}/{f.name}: expected invalid, but document passed")
            else:
                print(f"PASS  {group}/{f.name} (rejected: {errs[0].message[:70]})")

    # Every kind, command and mode has an example.
    assert {d["kind"] for d in valid_docs["provider-account"].values()} == {"vercel", "porkbun", "vps", "sentry"}
    seen = {(d["command"], d["mode"]) for d in valid_docs["setup-receipt"].values()}
    assert seen >= {(c, m) for c in COMMANDS for m in ("plan", "apply")}, seen

    # An unknown field is refused on every object of every example.
    refused = 0
    for group, docs in valid_docs.items():
        for name, doc in docs.items():
            for path, _ in objects(doc):
                for field in UNKNOWN_FIELDS:
                    bad = copy.deepcopy(doc)
                    at(bad, path)[field] = "x" * 40
                    assert not validators[group].is_valid(bad), f"{group}/{name}: {field} accepted at {path}"
                    refused += 1
    print(f"unknown secret-named fields refused: {refused}")

    # A value put where a path belongs is refused.
    refused = 0
    for name, doc in valid_docs["provider-account"].items():
        for path, obj in objects(doc):
            for field in [k for k in obj if k in PATH_FIELDS]:
                for value in VALUE_SHAPED:
                    bad = copy.deepcopy(doc)
                    at(bad, path)[field] = value
                    assert not validators["provider-account"].is_valid(bad), f"{name}: value accepted in {field}"
                    refused += 1
    assert refused >= len(PATH_FIELDS) * len(VALUE_SHAPED)
    print(f"value-shaped path fields refused: {refused}")

    # A secret step carries a name and set/kept, nothing else.
    refused = 0
    for name, doc in valid_docs["setup-receipt"].items():
        for i, step in enumerate(doc["steps"]):
            if not step["secret"]:
                continue
            for change in ({"current": "x" * 40}, {"wanted": "x" * 40}, {"result": "x" * 40},
                           {"target": "DB_PASSWORD=" + "x" * 40}):
                bad = copy.deepcopy(doc)
                bad["steps"][i].update(change)
                assert not validators["setup-receipt"].is_valid(bad), f"{name}: secret step accepted {list(change)}"
                refused += 1
    assert refused
    print(f"values on secret steps refused: {refused}")

    from platform_contracts.launcher.provider_account import LauncherProviderAccount
    from platform_contracts.launcher.setup_receipt import LauncherSetupReceipt
    for group, model in {"provider-account": LauncherProviderAccount, "setup-receipt": LauncherSetupReceipt}.items():
        for doc in valid_docs[group].values():
            back = model.model_validate(doc).model_dump(mode="json", exclude_unset=True)
            assert validators[group].is_valid(back), f"{group}: binding round-trip is not schema-valid"
    print("python bindings accept and round-trip every valid fixture")

    if failures:
        print(f"{failures} fixture(s) misbehaved")
        return 1
    print("launcher setup shapes OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
