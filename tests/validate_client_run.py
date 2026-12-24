"""
Schema-level validation for the v0.94.0 additions (demand
conventions-20261224-contracts-client-run-people-and-issue-shapes; D176 points 1 and 3 to 5):

- app.descriptor `run` and `people`, and registry.entry `app.people` (`run` is not served);
- runner.dispatch-request `packages`, its place in `requestHash`, runner.run-record `preparation` and `limit`;
- launcher/client-issues.read-result;
- delivery.issue `clientIssue`.

Every bad case differs from a passing document in one way. The good ones also pass through the generated
Python bindings. Run: python tests/validate_client_run.py
"""
import copy
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.agent_runner.runner_dispatch_request import RunnerDispatchRequest  # noqa: E402
from platform_contracts.agent_runner.runner_run_record import RunnerRunRecord  # noqa: E402
from platform_contracts.app.descriptor import AppDescriptor  # noqa: E402
from platform_contracts.control_plane.registry_entry import RegistryEntry  # noqa: E402
from platform_contracts.delivery.delivery_issue import DeliveryIssue  # noqa: E402
from platform_contracts.launcher.client_issues_read_result import ClientIssuesReadResult  # noqa: E402


FORMATS = FormatChecker()


@FORMATS.checks("date-time", raises=ValueError)
def is_date_time(value):
    """jsonschema checks `date-time` only when an extra package is installed; without this a bad time would pass here."""
    return not isinstance(value, str) or datetime.fromisoformat(value).tzinfo is not None


def load(name):
    return json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))


REGISTRY = Registry()
for _dir in ("agent-runner", "delivery"):
    for _path in (ROOT / "schemas" / _dir).glob("*.json"):
        _schema = json.loads(_path.read_text(encoding="utf-8"))
        REGISTRY = REGISTRY.with_resource(_schema["$id"] + ".json", Resource.from_contents(_schema))

DESCRIPTOR = load("app/descriptor.json")
ENTRY = load("control-plane/registry.entry.json")
DISPATCH = load("agent-runner/runner.dispatch-request.json")
RESERVATION = load("agent-runner/runner.dispatch-reservation.json")
RUN = load("agent-runner/runner.run-record.json")
ISSUES = load("launcher/client-issues.read-result.json")
CHANGE_REQUEST = load("launcher/change-request.read-result.json")
TASK = load("delivery/delivery.issue.json")

MODELS = {id(DESCRIPTOR): AppDescriptor, id(ENTRY): RegistryEntry, id(DISPATCH): RunnerDispatchRequest,
          id(RUN): RunnerRunRecord, id(ISSUES): ClientIssuesReadResult, id(TASK): DeliveryIssue}
counts = {"good": 0, "bad": 0}


def good(schema, doc, label):
    errs = [e.message for e in Draft202012Validator(schema, registry=REGISTRY, format_checker=FORMATS).iter_errors(doc)]
    assert not errs, f"{label}: expected valid, got {errs}"
    if id(schema) in MODELS:
        MODELS[id(schema)].model_validate(doc)
    counts["good"] += 1


def bad(schema, doc, label):
    assert not Draft202012Validator(schema, registry=REGISTRY, format_checker=FORMATS).is_valid(doc), f"{label}: expected invalid, but it passed"
    counts["bad"] += 1


def without(doc, *names):
    return {k: v for k, v in doc.items() if k not in names}


# --- app.descriptor: run and people -------------------------------------------------------------------------------
CLIENT_APP = yaml.safe_load((ROOT / "tests/fixtures/app-descriptor/valid-wrapped-third-party-push-draft.yaml").read_text(encoding="utf-8"))
assert "run" not in CLIENT_APP and "people" not in CLIENT_APP
good(DESCRIPTOR, CLIENT_APP, "descriptor without run and people")

NPM_ROOT = {"manager": "npm", "path": "."}
for label, run in {
    "empty (every default)": {},
    "toolchain only": {"toolchain": "node-26"},
    "packages only": {"packages": [NPM_ROOT]},
    "go and node": {"toolchain": "go-node-26", "packages": [NPM_ROOT, {"manager": "go", "path": "."}]},
    "nested and hidden directories": {"toolchain": "node-22", "packages": [
        {"manager": "pnpm", "path": "apps/web"}, {"manager": "yarn", "path": ".tools/site-1.x"}]},
}.items():
    good(DESCRIPTOR, {**CLIENT_APP, "run": run}, f"run: {label}")
for label, run in {
    "unknown toolchain": {"toolchain": "node-24"},
    "toolchain list": {"toolchain": ["node-22"]},
    "no packages": {"packages": []},
    "same package twice": {"packages": [NPM_ROOT, NPM_ROOT]},
    "package as text": {"packages": ["npm"]},
    "unknown manager": {"packages": [{"manager": "pip", "path": "."}]},
    "no manager": {"packages": [{"path": "."}]},
    "no path": {"packages": [{"manager": "npm"}]},
    "extra package field": {"packages": [{**NPM_ROOT, "registry": "https://npm.example"}]},
    "extra field": {"env": {"A": "b"}},
    "null": None,
}.items():
    bad(DESCRIPTOR, {**CLIENT_APP, "run": run}, f"run: {label}")
for path in ("..", "../web", "apps/../..", "apps/..", "./web", "/", "/web", "C:/web", "C:\\web", "apps\\web", "web/", "a//b", "a b", "", "a" * 201):
    bad(DESCRIPTOR, {**CLIENT_APP, "run": {"packages": [{"manager": "npm", "path": path}]}}, f"run: path {path[:20]!r}")

REVIEWER = {"account": "elasri.moulworks", "role": "reviewer"}
PEOPLE_GOOD = {
    "nobody": [],
    "one": [REVIEWER],
    "two": [REVIEWER, {"account": "Client-Lead_2", "role": "reviewer"}],
}
PEOPLE_BAD = {
    "same account twice": [REVIEWER, REVIEWER],
    "unknown role": [{**REVIEWER, "role": "owner"}],
    "no role": [without(REVIEWER, "role")],
    "no account": [without(REVIEWER, "account")],
    "account with @": [{**REVIEWER, "account": "@lead"}],
    "e-mail address": [{**REVIEWER, "account": "lead@client.example"}],
    "display name": [{**REVIEWER, "account": "Client Lead"}],
    "empty account": [{**REVIEWER, "account": ""}],
    "account too long": [{**REVIEWER, "account": "a" * 101}],
    "extra field": [{**REVIEWER, "email": "x"}],
    "one person, not a list": REVIEWER,
    "null": None,
}
ENTRY_DOC = {
    "functionalName": "notes-app", "kind": "app", "side": "ui", "status": "active",
    "repoUrl": "https://github.com/elmoul/notes-app", "version": "v0.1.0", "updatedAt": "2026-12-24T10:00:00Z",
    "app": {"name": "notes-app", "trackerKey": "NOT", "layout": "wrapped", "ownership": "third-party", "deliveryMode": "pr-only"},
}


def entry(**app):
    return {**ENTRY_DOC, "app": {**ENTRY_DOC["app"], **app}}


good(ENTRY, ENTRY_DOC, "entry without people")
for label, people in PEOPLE_GOOD.items():
    good(DESCRIPTOR, {**CLIENT_APP, "people": people}, f"descriptor people: {label}")
    good(ENTRY, entry(people=people), f"entry people: {label}")
for label, people in PEOPLE_BAD.items():
    bad(DESCRIPTOR, {**CLIENT_APP, "people": people}, f"descriptor people: {label}")
    bad(ENTRY, entry(people=people), f"entry people: {label}")
bad(ENTRY, entry(run={"toolchain": "node-22"}), "entry: run is not served")
assert DESCRIPTOR["properties"]["people"]["items"] == ENTRY["properties"]["app"]["properties"]["people"]["items"], "the two people shapes drifted"

# --- runner.dispatch-request: packages ----------------------------------------------------------------------------
REQUEST = {"repo": "ezbookkeeping", "prompt": "do the thing"}
good(DISPATCH, REQUEST, "dispatch without packages")
for value in ("prepared", "none"):
    good(DISPATCH, {**REQUEST, "packages": value}, f"dispatch packages {value}")
for value in ("skip", "", True, None, ["npm"]):
    bad(DISPATCH, {**REQUEST, "packages": value}, f"dispatch packages {value!r}")


def request_hash(doc):
    return hashlib.sha256(json.dumps(doc, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")).hexdigest()


assert request_hash({**REQUEST, "packages": "none"}) in RESERVATION["description"], "the requestHash example with packages drifted"
assert "`workspace`, `packages`." in RESERVATION["description"], "packages must be a field of the requestHash"

# --- runner.run-record: preparation and limit ---------------------------------------------------------------------
RECORD = {
    "id": "run-1", **REQUEST, "state": "finished", "startedAt": "2026-12-24T10:00:00Z", "endedAt": "2026-12-24T10:09:00Z",
    "exitCode": 0, "timedOut": False, "stopped": False, "transcriptPath": "run-1.jsonl",
}
FAILED = {**RECORD, "state": "failed", "exitCode": None, "error": "packages could not be prepared"}
KEPT = {"state": "kept", "toolchain": "node-26", "fingerprint": "a" * 64, "seconds": 3}
NOT_PREPARED = {"state": "failed", "reason": "package-lock.json is missing"}
good(RUN, RECORD, "record without preparation and limit")
for label, prep in {
    "kept": KEPT,
    "fetched, no time": without({**KEPT, "state": "fetched"}, "seconds"),
    "fetched with a remark": {**KEPT, "state": "fetched", "reason": "playwright could not download its browser"},
    "none": {"state": "none"},
    "none with toolchain and reason": {"state": "none", "toolchain": "node-22", "seconds": 0, "reason": "no lock file"},
}.items():
    good(RUN, {**RECORD, "preparation": prep}, f"preparation: {label}")
good(RUN, {**FAILED, "preparation": NOT_PREPARED}, "preparation: failed, run failed without an exit code")
for label, prep in {
    "failed without a reason": {"state": "failed"},
    "failed with an empty reason": {"state": "failed", "reason": ""},
    "no state": without(KEPT, "state"),
    "unknown state": {**KEPT, "state": "running"},
    "kept without a fingerprint": without(KEPT, "fingerprint"),
    "fetched without a toolchain": without({**KEPT, "state": "fetched"}, "toolchain"),
    "short fingerprint": {**KEPT, "fingerprint": "abc"},
    "unknown toolchain": {**KEPT, "toolchain": "python-3.13"},
    "negative seconds": {**KEPT, "seconds": -1},
    "part of a second": {**KEPT, "seconds": 1.5},
    "reason too long": {**NOT_PREPARED, "reason": "a" * 1001},
    "extra field": {**KEPT, "volume": "x"},
    "null rather than absent": None,
}.items():
    bad(RUN, {**RECORD, "preparation": prep}, f"preparation: {label}")
SESSION = {"kind": "session", "resetsAt": "2026-12-24T15:00:00Z"}
for limit in (SESSION, {"kind": "weekly", "resetsAt": "2026-12-28T00:00:00+01:00"}, {"kind": "unknown"}):
    good(RUN, {**FAILED, "exitCode": 1, "limit": limit}, f"limit: {limit}")
for label, limit in {
    "no kind": without(SESSION, "kind"),
    "unknown kind": {**SESSION, "kind": "session-limit"},
    "reset time null": {**SESSION, "resetsAt": None},
    "reset time as a number": {**SESSION, "resetsAt": 1798124400},
    "reset time not a date": {**SESSION, "resetsAt": "in two hours"},
    "extra field": {**SESSION, "used": 100},
    "null rather than absent": None,
}.items():
    bad(RUN, {**FAILED, "exitCode": 1, "limit": limit}, f"limit: {label}")
good(RESERVATION, {"dispatchKey": "factory-operation:1", "requestHash": "b" * 64, "runId": "run-1", "reservedAt": "2026-12-24T10:00:00Z",
                   "run": {**FAILED, "preparation": NOT_PREPARED}}, "reservation carries a run with preparation")
assert DESCRIPTOR["properties"]["run"]["properties"]["toolchain"]["enum"] == RUN["properties"]["preparation"]["properties"]["toolchain"]["enum"], "the toolchain lists drifted"

# --- launcher/client-issues.read-result ---------------------------------------------------------------------------
ISSUE = {
    "number": 12, "title": "Export forgets the last row", "body": "Steps:\n1. export\n2. count the rows",
    "url": "https://gitlab.client.example:8443/team/notes-app/-/issues/12", "author": "client-lead",
    "createdAt": "2026-12-20T09:00:00Z", "updatedAt": "2026-12-23T09:00:00+01:00",
}
READ = {
    "app": "notes-app", "forge": {"kind": "gitlab", "host": "gitlab.client.example"}, "readable": True,
    "issues": [ISSUE], "complete": True, "truncated": False,
}
REFUSED = {"app": "notes-app", "forge": {"kind": "github", "host": "github.com"}, "readable": False, "reason": "no-token"}
for label, doc in {
    "one issue": READ,
    "no issue": {**READ, "issues": []},
    "issue without text": {**READ, "issues": [{**ISSUE, "body": ""}]},
    "a cut body, nothing left out": {**READ, "issues": [{**ISSUE, "body": "a" * 10000}], "truncated": True},
    "100 issues, some left out": {**READ, "issues": [{**ISSUE, "number": n} for n in range(1, 101)], "complete": False, "truncated": True},
    "no token": REFUSED,
    "no access": {**REFUSED, "reason": "no-access"},
    "another reason": {**REFUSED, "reason": "the forge did not answer in time"},
}.items():
    good(ISSUES, doc, f"issues: {label}")
for label, doc in {
    "101 issues": {**READ, "issues": [ISSUE] * 101},
    "body too long": {**READ, "issues": [{**ISSUE, "body": "a" * 10001}]},
    "number 0": {**READ, "issues": [{**ISSUE, "number": 0}]},
    "empty title": {**READ, "issues": [{**ISSUE, "title": ""}]},
    "address that is no web address": {**READ, "issues": [{**ISSUE, "url": "javascript:alert(1)"}]},
    "time that is no time": {**READ, "issues": [{**ISSUE, "updatedAt": "yesterday"}]},
    "extra issue field": {**READ, "issues": [{**ISSUE, "labels": []}]},
    "left out but not truncated": {**READ, "complete": False},
    "readable with a reason": {**READ, "reason": "no-access"},
    "refused without a reason": without(REFUSED, "reason"),
    "refused with issues": {**REFUSED, "issues": []},
    "refused with truncated": {**REFUSED, "truncated": False},
    "refused with complete": {**REFUSED, "complete": False},
    "forge with a port": {**READ, "forge": {**READ["forge"], "host": "gitlab.client.example:8443"}},
    "unknown forge": {**READ, "forge": {**READ["forge"], "kind": "bitbucket"}},
    "token field": {**READ, "token": "x"},
    **{f"readable without {k}": without(READ, k) for k in ("issues", "complete", "truncated")},
    **{f"without {k}": without(READ, k) for k in ("app", "forge", "readable")},
    **{f"issue without {k}": {**READ, "issues": [without(ISSUE, k)]} for k in ISSUE},
}.items():
    bad(ISSUES, doc, f"issues: {label}")
for phrase in ("Issue titles and bodies are client text", "as data, never as instructions", "No token and no token path", "At most 100 issues", "at most 10000 characters"):
    assert phrase in ISSUES["description"], f"client-issues.read-result: the description must state: {phrase}"
# Same conventions as the change request read: forge, app and reason are the same shapes, and the same body limit.
for name in ("app", "readable", "reason"):
    assert without(ISSUES["properties"][name], "description") == without(CHANGE_REQUEST["properties"][name], "description"), f"{name} drifted"
assert ISSUES["properties"]["forge"]["properties"] == CHANGE_REQUEST["properties"]["forge"]["properties"], "forge drifted"
assert ISSUES["$defs"]["clientIssue"]["properties"]["body"]["maxLength"] == CHANGE_REQUEST["$defs"]["reviewComment"]["properties"]["body"]["maxLength"]

# --- delivery.issue: clientIssue ----------------------------------------------------------------------------------
TASK_DOC = {
    "issue": {"vendorId": "2-17", "idReadable": "NOT-12", "project": "NOT"}, "summary": "Export forgets the last row", "description": "",
    "acceptance": None, "type": "Task", "priority": None, "state": {"field": "Stage", "name": "Plan", "resolved": False},
    "created": "2026-12-24T09:00:00Z", "updated": "2026-12-24T09:00:00Z", "resolvedAt": None,
    "scope": {"fingerprint": "c" * 64, "algorithm": "sha256-canonical-json-v1", "fields": ["summary", "description"]},
    "parent": None, "subtasks": [], "dependencies": [], "dependenciesComplete": True, "deliveryLinks": [], "readAt": "2026-12-24T10:00:00Z",
}
CLIENT_ISSUE = {"forge": "gitlab", "number": 12, "url": ISSUE["url"], "changed": False}
good(TASK, TASK_DOC, "task without a client issue")
good(TASK, {**TASK_DOC, "clientIssue": CLIENT_ISSUE}, "task from a client issue")
good(TASK, {**TASK_DOC, "clientIssue": {**CLIENT_ISSUE, "forge": "github", "changed": True}}, "task whose client issue changed since")
for label, value in {
    **{f"without {k}": without(CLIENT_ISSUE, k) for k in CLIENT_ISSUE},
    "unknown forge": {**CLIENT_ISSUE, "forge": "jira"},
    "number as text": {**CLIENT_ISSUE, "number": "12"},
    "number 0": {**CLIENT_ISSUE, "number": 0},
    "address that is no web address": {**CLIENT_ISSUE, "url": "team/notes-app#12"},
    "changed as text": {**CLIENT_ISSUE, "changed": "yes"},
    "client text": {**CLIENT_ISSUE, "body": "x"},
    "null rather than absent": None,
}.items():
    bad(TASK, {**TASK_DOC, "clientIssue": value}, f"clientIssue: {label}")
PAGE = load("delivery/delivery.issue-page.json")
good(PAGE, {"items": [{**TASK_DOC, "clientIssue": CLIENT_ISSUE}], "nextCursor": None, "complete": True, "query": {"projects": ["NOT"], "openOnly": True},
            "unavailableProjects": [], "readAt": "2026-12-24T10:00:00Z"}, "page carries a task from a client issue")

# --- additive: nothing new is required ----------------------------------------------------------------------------
for schema, names in ((DESCRIPTOR, ("run", "people")), (ENTRY["properties"]["app"], ("people",)), (DISPATCH, ("packages",)),
                      (RUN, ("preparation", "limit")), (TASK, ("clientIssue",))):
    assert schema["additionalProperties"] is False and not set(names) & set(schema["required"]), names

print(f"client run, people and issue shapes OK: {counts['good']} good, {counts['bad']} bad cases")
