"""
Schema-level validation for the launcher connection shapes (demand
conventions-20261213-contracts-launcher-connection-shapes): connection, connection-test, connection-run,
branch-status and publication-receipt under schemas/launcher/, plus the Phase 6 additions (forge.port and
openToken on a connection, and change-request.read-result; demand
conventions-20261223-contracts-phase6-connection-port-token-and-forge-read).

Fixtures: tests/fixtures/launcher-connection/<schema>/valid-*.json must pass, invalid-*.json must be
rejected. Valid fixtures also round-trip through the generated Python binding where the binding is a plain
model (the oneOf receipt is checked through each of its variants). Also asserts the description promises the
demand asks for, and that no schema has a field able to hold a secret value.
Run: python tests/validate_launcher_connection.py
"""
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures" / "launcher-connection"
SCHEMAS = ROOT / "schemas" / "launcher"
sys.path.insert(0, str(ROOT / "gen" / "python"))

GROUPS = {
    "connection": "connection.json",
    "connection-test": "connection-test.json",
    "connection-run": "connection-run.json",
    "branch-status": "branch-status.json",
    "publication-receipt": "publication-receipt.json",
    "change-request.read-result": "change-request.read-result.json",
}

PHRASES = {
    "connection": ["No secret value ever appears in this record", "never the key", "a reference and never the token", "no default", "`code.credential`"],
    "connection-test": ["is a dry run that writes nothing", "`not-checked` is never counted as `ok`", "scrubbed of file paths and tokens"],
    "connection-run": ["No token and no token path"],
    "branch-status": ["`identity`", "absent when the app names no connection", "unknown_branch"],
    "publication-receipt": ["23 identity mismatch", "`identity-mismatch`", "**One `oneOf`", "No secret value ever appears in a receipt", "**24 release-not-owner", "25 release-sha-not-on-integration", "26 release-branch-moved", "27 release-tag-exists", "`release-merge`", "`release-tag`"],
    "change-request.read-result": ["Comment bodies are client text", "as data, never as instructions", "No token and no token path", "At most 100 comments", "at most 10000 characters"],
}

SECRET_NAMES = re.compile(r"(password|passphrase|secret|privatekey|^token$|^value$)", re.I)


def walk_property_names(node, out):
    if isinstance(node, dict):
        for key, val in node.items():
            if key == "properties" and isinstance(val, dict):
                out.extend(val.keys())
            walk_property_names(val, out)
    elif isinstance(node, list):
        for item in node:
            walk_property_names(item, out)


def main():
    failures = 0
    for group, fname in GROUPS.items():
        schema = json.loads((SCHEMAS / fname).read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for phrase in PHRASES[group]:
            assert phrase in schema["description"], f"{fname}: description must state: {phrase}"
        names = []
        walk_property_names(schema, names)
        bad = [n for n in names if SECRET_NAMES.search(n)]
        assert not bad, f"{fname}: a property name suggests a secret value: {bad}"

        files = sorted((FIXTURES / group).glob("*.json"))
        assert any(f.name.startswith("valid-") for f in files) and any(f.name.startswith("invalid-") for f in files), group
        for f in files:
            doc = json.loads(f.read_text(encoding="utf-8"))
            errs = list(validator.iter_errors(doc))
            if f.name.startswith("valid-"):
                if errs:
                    failures += 1
                    print(f"FAIL  {group}/{f.name}: expected valid, got {[e.message[:90] for e in errs]}")
                else:
                    print(f"PASS  {group}/{f.name}")
            else:
                assert f.name.startswith("invalid-"), f.name
                if not errs:
                    failures += 1
                    print(f"FAIL  {group}/{f.name}: expected invalid, but document passed")
                else:
                    print(f"PASS  {group}/{f.name} (rejected: {errs[0].message[:70]})")

    # Specific promises beyond the fixtures.
    conn = json.loads((SCHEMAS / "connection.json").read_text(encoding="utf-8"))
    assert "attribution" not in conn["required"] and "default" not in conn["properties"]["attribution"]
    assert conn["properties"]["attribution"]["enum"] == ["named", "not-named"]
    assert conn["properties"]["source"]["enum"] == ["connections", "legacy-credentials"]
    assert conn["properties"]["name"]["maxLength"] == 64 and conn["properties"]["name"]["pattern"] == "^[a-z][a-z0-9-]*$"
    run = json.loads((SCHEMAS / "connection-run.json").read_text(encoding="utf-8"))
    assert "readToken" not in run["properties"] and "token" not in run["properties"]
    test = json.loads((SCHEMAS / "connection-test.json").read_text(encoding="utf-8"))
    assert set(test["required"]) >= {"whoAmI", "read", "push", "email"}
    pub = json.loads((SCHEMAS / "publication-receipt.json").read_text(encoding="utf-8"))
    assert 23 in pub["oneOf"][0]["properties"]["exitCode"]["enum"]
    assert 23 not in pub["oneOf"][1]["properties"]["exitCode"]["enum"]
    assert [v["properties"]["command"].get("const") for v in pub["oneOf"][1:]] == ["merge-pull-request", "release-merge", "release-tag"]
    for v in pub["oneOf"][2:]:
        codes = set(v["properties"]["exitCode"]["enum"]) - {None}
        assert {24, 25, 26, 27} <= codes and 23 not in codes, "release receipts list 24-27 and not 23"
    assert not ({24, 25, 26, 27} & set(pub["oneOf"][0]["properties"]["exitCode"]["enum"])), "24-27 are release-only"
    assert not ({24, 25, 26, 27} & set(pub["oneOf"][1]["properties"]["exitCode"]["enum"])), "24-27 are release-only"
    assert pub["oneOf"][3]["properties"]["annotated"]["const"] is True

    # Phase 6: openToken is a path reference, for GitHub only. Each case differs from a passing record in one way.
    conn_validator = Draft202012Validator(conn, format_checker=FormatChecker())
    github = json.loads((FIXTURES / "connection" / "valid-github-open-token.json").read_text(encoding="utf-8"))
    assert conn_validator.is_valid(github)
    refused = {
        "openToken on gitlab": {**github, "forge": {"kind": "gitlab", "host": "gitlab.com"}},
        "openToken with a value": {**github, "openToken": {**github["openToken"], "value": "x"}},
        "openToken with a token": {**github, "openToken": {**github["openToken"], "token": "x"}},
        "openToken as a string": {**github, "openToken": "x"},
        "openToken path that is not a path": {**github, "openToken": {"path": "x"}},
        "readToken with a value": {**github, "readToken": {"path": "/s/t", "value": "x"}},
        "top-level token": {**github, "token": "x"},
    }
    for label, doc in refused.items():
        assert not conn_validator.is_valid(doc), f"connection.json must refuse: {label}"
    assert "out of scope: `forge.host`" not in conn["description"]
    assert "port" not in conn["properties"]["forge"]["required"] and "openToken" not in conn["required"]
    for used_for in ("change-request state", "pipeline and check status", "review comments", "Dependabot alerts"):
        assert used_for in conn["properties"]["readToken"]["description"], used_for

    # Python bindings: each plain model accepts every valid fixture.
    from platform_contracts.launcher.connection import LauncherConnection
    from platform_contracts.launcher.connection_test import LauncherConnectionTest
    from platform_contracts.launcher.connection_run import LauncherConnectionRun
    from platform_contracts.launcher.branch_status import LauncherBranchStatus
    from platform_contracts.launcher.change_request_read_result import ChangeRequestReadResult
    models = {"change-request.read-result": ChangeRequestReadResult,
              "connection": LauncherConnection, "connection-test": LauncherConnectionTest,
              "connection-run": LauncherConnectionRun, "branch-status": LauncherBranchStatus}
    for group, model in models.items():
        for f in sorted((FIXTURES / group).glob("valid-*.json")):
            model.model_validate(json.loads(f.read_text(encoding="utf-8")))
    from platform_contracts.launcher import publication_receipt as pr
    variants = {"merge-pull-request": pr.LauncherPublicationReceipt2, "release-merge": pr.LauncherPublicationReceipt3,
                "release-tag": pr.LauncherPublicationReceipt4}
    for f in sorted((FIXTURES / "publication-receipt").glob("valid-*.json")):
        doc = json.loads(f.read_text(encoding="utf-8"))
        want = variants.get(doc.get("command"), pr.LauncherPublicationReceipt1)
        want.model_validate(doc)
    print("python bindings accept every valid fixture")

    if failures:
        print(f"{failures} fixture(s) misbehaved")
        return 1
    print("launcher connection shapes OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
