"""
Schema-level validation for schemas/factory/release.record.json (release.record/1; demand
conventions-20261214-contracts-release-shapes).

Fixtures: tests/fixtures/release-record/valid-*.json must pass, invalid-*.json must be rejected. Valid
fixtures also round-trip through the generated Python binding. Also asserts the description promises the
demand asks for and that no property is able to hold a secret value.
Run: python tests/validate_release_record.py
"""
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures" / "release-record"
SCHEMA = json.loads((ROOT / "schemas" / "factory" / "release.record.json").read_text(encoding="utf-8"))
sys.path.insert(0, str(ROOT / "gen" / "python"))

PHRASES = ["`schemas/factory/`", "**Owner only.**", "derived-from-owner-release", "No secret value ever appears in a release record"]
SECRET_NAMES = re.compile(r"(password|passphrase|secret|privatekey|^token$|^value$)", re.I)


def property_names(node, out):
    if isinstance(node, dict):
        for key, val in node.items():
            if key == "properties" and isinstance(val, dict):
                out.extend(val.keys())
            property_names(val, out)
    elif isinstance(node, list):
        for item in node:
            property_names(item, out)


def main():
    Draft202012Validator.check_schema(SCHEMA)
    for phrase in PHRASES:
        assert phrase in SCHEMA["description"], f"description must state: {phrase}"
    names = []
    property_names(SCHEMA, names)
    # `secret` is allowed only as the boolean flag on a server-settings row (v0.79.0): it marks a key, it holds no value.
    flag = SCHEMA["properties"]["serverSettings"]["properties"]["added"]["items"]["properties"]["secret"]
    assert flag["type"] == "boolean", "serverSettings.added[].secret must stay a boolean flag"
    assert names.count("secret") == 1, "`secret` may name only the server-settings flag"
    bad = [n for n in names if SECRET_NAMES.search(n) and n != "secret"]
    assert not bad, f"a property name suggests a secret value: {bad}"
    props = SCHEMA["properties"]
    assert props["actor"]["properties"]["kind"]["enum"] == ["owner"]
    assert props["steps"]["items"]["properties"]["name"]["enum"] == ["freeze", "merge", "tag", "deploy", "prove", "close-out", "rollback"]
    assert props["state"]["enum"] == ["proposed", "running", "released", "failed", "rolled-back"]
    assert props["issuesDone"]["items"]["properties"]["basis"]["const"] == "derived-from-owner-release"
    assert "serverSettings" not in SCHEMA["required"] and "redeploys" not in SCHEMA["required"], "v0.79.0 fields stay optional"
    assert props["serverSettings"]["properties"]["added"]["items"]["properties"]["source"]["enum"] == ["release-diff", "task-review"]
    assert props["redeploys"]["items"]["properties"]["outcome"]["enum"] == ["running", "proved", "failed"]

    validator = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
    failures = 0
    files = sorted(FIXTURES.glob("*.json"))
    assert any(f.name.startswith("valid-") for f in files) and any(f.name.startswith("invalid-") for f in files)
    valid_docs = []
    for f in files:
        doc = json.loads(f.read_text(encoding="utf-8"))
        errs = list(validator.iter_errors(doc))
        if f.name.startswith("valid-"):
            if errs:
                failures += 1
                print(f"FAIL  release-record/{f.name}: expected valid, got {[e.message[:90] for e in errs]}")
            else:
                valid_docs.append(doc)
                print(f"PASS  release-record/{f.name}")
        else:
            assert f.name.startswith("invalid-"), f.name
            if not errs:
                failures += 1
                print(f"FAIL  release-record/{f.name}: expected invalid, but document passed")
            else:
                print(f"PASS  release-record/{f.name} (rejected: {errs[0].message[:70]})")

    from platform_contracts.factory.release_record import ReleaseRecord
    for doc in valid_docs:
        ReleaseRecord.model_validate(doc)
    print("python binding accepts every valid fixture")

    if failures:
        print(f"{failures} fixture(s) misbehaved")
        return 1
    print("release record OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
