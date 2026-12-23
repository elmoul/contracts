"""
Schema-level validation for the Phase 6 part 1b shapes, connecting a client repository (demand
conventions-20261223-contracts-phase6-client-project-shapes): youtrack/planner.client-project-request,
youtrack/planner.client-project-response and launcher/onboard-client-receipt.

Fixtures (also the examples): tests/fixtures/client-onboarding/<shape>/valid-*.json must pass and
invalid-*.json must be rejected. Valid fixtures also round-trip through the Python bindings. Beyond the
fixtures it proves that no object accepts an unknown field, that the receipt refuses a secret-shaped or
key-path-shaped string in every string field, that the parts copied from planner.brief-project-response
have not drifted, and that each example `appYaml` is a valid app.descriptor agreeing with its receipt.
Run: python tests/validate_client_onboarding.py
"""
import copy
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures" / "client-onboarding"
SCHEMAS = ROOT / "schemas"
sys.path.insert(0, str(ROOT / "gen" / "python"))

SHAPES = {
    "client-project-request": "youtrack/planner.client-project-request",
    "client-project-response": "youtrack/planner.client-project-response",
    "onboard-client-receipt": "launcher/onboard-client-receipt",
}
UNKNOWN_FIELDS = ["token", "secret", "password", "privateKey", "sshKey", "keyPath", "tokenFile", "readToken", "credential"]

# Obviously fake, built at run time so no secret scanner reads this file as holding one.
VALUE_SHAPED = [
    "ghp_" + "0" * 36,
    "github_pat_" + "0" * 40,
    "glpat-" + "0" * 20,
    "-----BEGIN " + "OPENSSH PRIVATE KEY-----",
    "Bearer " + "0" * 30,
    "https://oauth2:" + "0" * 20 + "@gitlab.example.com/a/b",
    "https://" + "0" * 40 + "@github.com/a/b",
    "/home/owner/.ssh/acme",
    "C:\\Users\\owner\\.ssh\\acme",
    "/keys/id_ed25519",
    "/keys/acme.pem",
    "/keys/acme.token",
]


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


def strings(node, path=()):
    """Every string inside a document, as its path."""
    if isinstance(node, str):
        yield path
    elif isinstance(node, dict):
        for key, val in node.items():
            yield from strings(val, path + (key,))
    elif isinstance(node, list):
        for i, val in enumerate(node):
            yield from strings(val, path + (i,))


def at(doc, path):
    for part in path:
        doc = doc[part]
    return doc


def main():
    failures = 0
    validators, valid_docs = {}, {}
    for shape, rel in SHAPES.items():
        schema = load(SCHEMAS / f"{rel}.json")
        Draft202012Validator.check_schema(schema)
        validators[shape] = Draft202012Validator(schema, format_checker=FormatChecker())

        files = sorted((FIXTURES / shape).glob("*.json"))
        assert any(f.name.startswith("valid-") for f in files) and any(f.name.startswith("invalid-") for f in files), shape
        valid_docs[shape] = {}
        for f in files:
            assert f.name.startswith(("valid-", "invalid-")), f.name
            doc = load(f)
            errs = list(validators[shape].iter_errors(doc))
            if f.name.startswith("valid-"):
                valid_docs[shape][f.name] = doc
                if errs:
                    failures += 1
                    print(f"FAIL  {shape}/{f.name}: expected valid, got {[e.message[:90] for e in errs]}")
                else:
                    print(f"PASS  {shape}/{f.name}")
            elif not errs:
                failures += 1
                print(f"FAIL  {shape}/{f.name}: expected invalid, but document passed")
            else:
                print(f"PASS  {shape}/{f.name} (rejected: {errs[0].message[:70]})")

    # An unknown field is refused on every object of every example.
    refused = 0
    for shape, docs in valid_docs.items():
        for name, doc in docs.items():
            for path, _ in objects(doc):
                for field in UNKNOWN_FIELDS:
                    bad = copy.deepcopy(doc)
                    at(bad, path)[field] = "x" * 40
                    assert not validators[shape].is_valid(bad), f"{shape}/{name}: {field} accepted at {path}"
                    refused += 1
    print(f"unknown secret-named fields refused: {refused}")

    # A value-shaped string is refused in every string field of the launcher receipt.
    refused = 0
    for name, doc in valid_docs["onboard-client-receipt"].items():
        for path in strings(doc):
            for value in VALUE_SHAPED:
                bad = copy.deepcopy(doc)
                at(bad, path[:-1])[path[-1]] = value
                assert not validators["onboard-client-receipt"].is_valid(bad), f"{name}: {value[:12]} accepted at {path}"
                refused += 1
                # The same value inside a longer line.
                if path[-1] in ("reason", "line", "result", "appYaml"):
                    bad = copy.deepcopy(doc)
                    at(bad, path[:-1])[path[-1]] = f"read {value} and stopped"
                    assert not validators["onboard-client-receipt"].is_valid(bad), f"{name}: {value[:12]} accepted inside {path}"
                    refused += 1
    assert refused
    print(f"value-shaped strings refused: {refused}")

    # The parts shared with the from-brief answer are the same shapes.
    brief = load(SCHEMAS / "youtrack" / "planner.brief-project-response.json")["properties"]
    request = load(SCHEMAS / "youtrack" / "planner.brief-project-request.json")["properties"]
    mine = load(SCHEMAS / f"{SHAPES['client-project-response']}.json")["properties"]
    assert mine["stage"] == brief["stage"]
    assert mine["ownerSteps"]["items"] == brief["ownerSteps"]["items"]
    assert set(mine["project"]["properties"]) == set(brief["project"]["properties"])
    key = load(SCHEMAS / f"{SHAPES['client-project-request']}.json")["properties"]["projectKey"]
    assert key["pattern"] == request["projectKey"]["pattern"]
    print("shared parts match planner.brief-project-request/response")

    # Each example app.yaml is a valid descriptor that says what its receipt says.
    descriptor = Draft202012Validator(load(SCHEMAS / "app" / "descriptor.json"))
    seen = 0
    for name, doc in valid_docs["onboard-client-receipt"].items():
        if "appYaml" not in doc:
            continue
        app = yaml.safe_load(doc["appYaml"])
        errs = [e.message[:90] for e in descriptor.iter_errors(app)]
        assert not errs, f"{name}: appYaml is not a valid descriptor: {errs}"
        assert (app["name"], app["display"], app["tracker"]["youtrack"], app["code"]["credential"],
                app["code"]["integrationBranch"], app["delivery"]["pr"], app["delivery"]["mode"], app["policy"]["ai"]) == (
            doc["app"], doc["display"], doc["trackerKey"], doc["connection"],
            doc["integrationBranch"], doc["pr"], "pr-only", doc["ai"]), name
        seen += 1
    assert seen
    print(f"appYaml examples are valid descriptors: {seen}")

    from platform_contracts.launcher.onboard_client_receipt import LauncherOnboardClientReceipt
    from platform_contracts.youtrack.planner_client_project_request import PlannerClientProjectRequest
    from platform_contracts.youtrack.planner_client_project_response import PlannerClientProjectResponse
    models = {
        "client-project-request": PlannerClientProjectRequest,
        "client-project-response": PlannerClientProjectResponse,
        "onboard-client-receipt": LauncherOnboardClientReceipt,
    }
    for shape, model in models.items():
        for doc in valid_docs[shape].values():
            back = model.model_validate(doc).model_dump(mode="json", exclude_unset=True)
            assert back == doc, f"{shape}: binding round-trip changed the document"
    print("python bindings accept and round-trip every valid fixture")

    if failures:
        print(f"{failures} fixture(s) misbehaved")
        return 1
    print("client onboarding shapes OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
