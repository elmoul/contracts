"""
Schema-level validation for the shared verification job shapes (Factory roadmap Phase 2, D166 point 4):
schemas/agent-runner/verification.{test-receipt,record,request,result}.json and
schemas/launcher/checks.read-result.json. The descriptor's `commands.testTimeoutMs` is covered by
validate_app_descriptor.py, and a receipt/record carried as delivery evidence by validate_delivery.py.

Also round-trips the good fixtures through the generated Python bindings, and checks the conditional rules
that the bindings do not enforce (they are tested against the schema).
Run: python tests/validate_verification.py
"""
import copy
import hashlib
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent.parent
RUNNER = ROOT / "schemas" / "agent-runner"
LAUNCHER = ROOT / "schemas" / "launcher"

COMMIT = "a" * 40
BASE = "b" * 40
EMPTY_SHA = hashlib.sha256(b"").hexdigest()
LOG_SHA = hashlib.sha256(b"BUILD SUCCESS").hexdigest()


def load(directory: Path, name: str) -> dict:
    return json.loads((directory / name).read_text(encoding="utf-8"))


def registry() -> Registry:
    reg = Registry()
    for path in RUNNER.glob("verification.*.json"):
        resource = Resource.from_contents(json.loads(path.read_text(encoding="utf-8")))
        reg = reg.with_resource(resource.contents["$id"], resource)
        reg = reg.with_resource("https://platform/contracts/agent-runner/" + path.name, resource)
    return reg


def finding_id(file: str, rule: str, summary: str) -> str:
    return hashlib.sha256("\n".join([file, rule, summary]).encode("utf-8")).hexdigest()


# --- test receipt -------------------------------------------------------------------------------

LOG = {"location": "receipts/9f0e2b1a/test.log", "sha256": LOG_SHA, "bytes": 13, "tail": "BUILD SUCCESS"}
RECEIPT_PASSED = {
    "receiptId": "9f0e2b1a-1111-2222-3333-444455556666",
    "repository": "note-taker",
    "commit": COMMIT,
    "command": ["mvn", "-B", "test"],
    "timeoutMs": 600000,
    "exitCode": 0,
    "timedOut": False,
    "durationMs": 41000,
    "result": "passed",
    "log": LOG,
    "startedAt": "2026-12-12T10:00:00Z",
    "finishedAt": "2026-12-12T10:00:41Z",
    "producer": "agent-runner",
}
RECEIPT_FAILED = {**RECEIPT_PASSED, "exitCode": 1, "result": "failed", "reason": "exit code 1: 3 tests failed"}
RECEIPT_TIMED_OUT = {**RECEIPT_PASSED, "exitCode": None, "timedOut": True, "durationMs": 600000,
                     "result": "timed-out", "reason": "ended after the 600000 ms limit"}
RECEIPT_TIMED_OUT_WITH_STATUS = {**RECEIPT_TIMED_OUT, "exitCode": 143}
RECEIPT_NOT_DECLARED = {**RECEIPT_PASSED, "command": [], "exitCode": None, "durationMs": 0, "result": "not-declared",
                        "reason": "the descriptor declares no commands.test",
                        "log": {"location": "receipts/none", "sha256": EMPTY_SHA, "bytes": 0, "tail": ""}}
RECEIPT_COULD_NOT_RUN = {**RECEIPT_PASSED, "exitCode": None, "durationMs": 0, "result": "could-not-run",
                         "reason": "program not found: mvn",
                         "log": {"location": "receipts/none", "sha256": EMPTY_SHA, "bytes": 0, "tail": ""}}


def without(doc: dict, *keys: str) -> dict:
    return {k: v for k, v in doc.items() if k not in keys}


def mut(doc: dict, **changes) -> dict:
    out = copy.deepcopy(doc)
    out.update(changes)
    return out


RECEIPT_CASES = [
    ("passed", RECEIPT_PASSED, True),
    ("failed", RECEIPT_FAILED, True),
    ("timed-out, no exit status", RECEIPT_TIMED_OUT, True),
    ("timed-out, killed with status 143", RECEIPT_TIMED_OUT_WITH_STATUS, True),
    ("not-declared", RECEIPT_NOT_DECLARED, True),
    ("could-not-run", RECEIPT_COULD_NOT_RUN, True),
    ("passed may carry a reason", mut(RECEIPT_PASSED, reason="ok"), True),
    ("tail exactly 4000 chars", mut(RECEIPT_PASSED, log={**LOG, "tail": "x" * 4000}), True),
    ("passed with nonzero exit code", mut(RECEIPT_PASSED, exitCode=2), False),
    ("passed with null exit code", mut(RECEIPT_PASSED, exitCode=None), False),
    ("passed but timedOut", mut(RECEIPT_PASSED, timedOut=True), False),
    ("passed with empty command", mut(RECEIPT_PASSED, command=[]), False),
    ("failed with exit 0", mut(RECEIPT_FAILED, exitCode=0), False),
    ("failed with null exit code", mut(RECEIPT_FAILED, exitCode=None), False),
    ("failed without reason", without(RECEIPT_FAILED, "reason"), False),
    ("timed-out but timedOut false", mut(RECEIPT_TIMED_OUT, timedOut=False), False),
    ("timed-out without reason", without(RECEIPT_TIMED_OUT, "reason"), False),
    ("not-declared without reason", without(RECEIPT_NOT_DECLARED, "reason"), False),
    ("not-declared with an exit code", mut(RECEIPT_NOT_DECLARED, exitCode=0), False),
    ("could-not-run with an exit code", mut(RECEIPT_COULD_NOT_RUN, exitCode=0), False),
    ("could-not-run without reason", without(RECEIPT_COULD_NOT_RUN, "reason"), False),
    ("unknown result", mut(RECEIPT_PASSED, result="green"), False),
    ("tail over 4000 chars", mut(RECEIPT_PASSED, log={**LOG, "tail": "x" * 4001}), False),
    ("short commit", mut(RECEIPT_PASSED, commit="abc1234"), False),
    ("command as shell string", mut(RECEIPT_PASSED, command="mvn -B test"), False),
    ("producer is not agent-runner", mut(RECEIPT_PASSED, producer="launcher"), False),
    ("missing log", without(RECEIPT_PASSED, "log"), False),
    ("log sha256 not hex", mut(RECEIPT_PASSED, log={**LOG, "sha256": "zz"}), False),
    ("log without bytes", mut(RECEIPT_PASSED, log=without(LOG, "bytes")), False),
    ("timeoutMs zero", mut(RECEIPT_PASSED, timeoutMs=0), False),
    ("negative durationMs", mut(RECEIPT_PASSED, durationMs=-1), False),
    ("extra property", mut(RECEIPT_PASSED, verdict="fine"), False),
    ("missing receiptId", without(RECEIPT_PASSED, "receiptId"), False),
]

# --- verification record ------------------------------------------------------------------------

FINDING_BLOCKING = {
    "id": finding_id("src/Notes.java", "no-swallowed-exception", "catch block drops the exception"),
    "file": "src/Notes.java",
    "line": 42,
    "rule": "no-swallowed-exception",
    "severity": "blocking",
    "summary": "catch block drops the exception",
    "evidence": "`catch (Exception e) {}` at line 42 hides a failed save.",
}
FINDING_ADVISORY = {
    "id": finding_id("README.md", "docs-current", "README does not mention the new flag"),
    "file": "README.md",
    "rule": "docs-current",
    "severity": "advisory",
    "summary": "README does not mention the new flag",
    "evidence": "The Usage section lists three flags, the code parses four.",
}
CRITERION_OK = {"criterion": "Notes can be pinned", "status": "checked-ok",
                "evidence": "NoteService.pin() sets pinned and NoteServiceTest.pin covers it."}
CRITERION_FAILED = {"criterion": "Pinned notes sort first", "status": "checked-failed",
                    "evidence": "The query orders by createdAt only."}
CRITERION_NOT_CHECKABLE = {"criterion": "The deployed page shows the pin", "status": "not-checkable"}
RECORD_PASS = {
    "subject": {"repository": "note-taker", "commit": COMMIT},
    "promise": {"kind": "factory-task", "id": "NOT-12", "criteriaCount": 1},
    "result": "pass",
    "criteria": [CRITERION_OK],
    "findings": [FINDING_ADVISORY],
    "receipt": {"receiptId": RECEIPT_PASSED["receiptId"], "result": "passed"},
    "reviewer": {"runtime": "claude-code", "model": "claude-opus-5-5", "effort": "high"},
}
RECORD_FAIL = {
    **RECORD_PASS,
    "subject": {"repository": "note-taker", "commit": COMMIT, "base": BASE},
    "promise": {"kind": "demand", "id": "conventions-20261212-note-taker-pin", "criteriaCount": 3},
    "result": "fail",
    "reason": "One criterion failed and one finding blocks.",
    "criteria": [CRITERION_OK, CRITERION_FAILED, CRITERION_NOT_CHECKABLE],
    "findings": [FINDING_BLOCKING, FINDING_ADVISORY],
}
RECORD_COULD_NOT_RUN = {**RECORD_PASS, "result": "could-not-run", "reason": "The commit is not in the export.",
                        "criteria": [], "findings": [], "receipt": None}


def with_criterion(criterion: dict) -> dict:
    return mut(RECORD_PASS, criteria=[criterion])


def with_finding(**changes) -> dict:
    return mut(RECORD_PASS, findings=[{**FINDING_BLOCKING, **changes}])


RECORD_CASES = [
    ("pass", RECORD_PASS, True),
    ("fail with base, findings and a not-checkable criterion", RECORD_FAIL, True),
    ("could-not-run with no receipt", RECORD_COULD_NOT_RUN, True),
    ("pass with a reason", mut(RECORD_PASS, reason="All criteria hold."), True),
    ("finding without line", mut(RECORD_PASS, findings=[FINDING_ADVISORY]), True),
    ("fail without reason", without(RECORD_FAIL, "reason"), False),
    ("could-not-run without reason", without(RECORD_COULD_NOT_RUN, "reason"), False),
    ("result outside enum", mut(RECORD_PASS, result="ok"), False),
    ("checked-ok without evidence", with_criterion({"criterion": "x", "status": "checked-ok"}), False),
    ("checked-ok with blank evidence", with_criterion({"criterion": "x", "status": "checked-ok", "evidence": "  \n"}), False),
    ("checked-ok with empty evidence", with_criterion({"criterion": "x", "status": "checked-ok", "evidence": ""}), False),
    ("checked-failed without evidence is allowed", with_criterion({"criterion": "x", "status": "checked-failed"}), True),
    ("criterion status outside enum", with_criterion({"criterion": "x", "status": "maybe", "evidence": "e"}), False),
    ("finding severity outside enum", with_finding(severity="major"), False),
    ("finding with line 0", with_finding(line=0), False),
    ("finding id not a sha256", with_finding(id="finding-1"), False),
    ("finding rule not an id", with_finding(rule="No Swallowed Exceptions"), False),
    ("finding without evidence", mut(RECORD_PASS, findings=[without(FINDING_BLOCKING, "evidence")]), False),
    ("finding without file", mut(RECORD_PASS, findings=[without(FINDING_BLOCKING, "file")]), False),
    ("old commands[] list is not carried", mut(RECORD_PASS, commands=[{"command": "mvn test", "exitCode": 0}]), False),
    ("receipt result outside enum", mut(RECORD_PASS, receipt={"receiptId": RECEIPT_PASSED["receiptId"], "result": "green"}), False),
    ("receipt missing", without(RECORD_PASS, "receipt"), False),
    ("reviewer without effort", mut(RECORD_PASS, reviewer={"runtime": "claude-code", "model": "m"}), False),
    ("promise kind outside enum", mut(RECORD_PASS, promise={"kind": "issue", "id": "x", "criteriaCount": 1}), False),
    ("promise without criteriaCount", mut(RECORD_PASS, promise={"kind": "demand", "id": "x"}), False),
    ("subject with a short commit", mut(RECORD_PASS, subject={"repository": "note-taker", "commit": "abc"}), False),
    ("extra property", mut(RECORD_PASS, score=9), False),
]

# --- verification request -----------------------------------------------------------------------

REQUEST = {
    "key": "factory-verification:9f0e2b1a-1111-2222-3333-444455556666",
    "repository": "note-taker",
    "commit": COMMIT,
    "promise": {"kind": "factory-task", "id": "NOT-12", "title": "Pin a note",
                "criteria": ["Notes can be pinned", "Pinned notes sort first"], "plan": "1. Add pin()\n2. Sort"},
    "steps": {"test": True, "review": True},
    "correlation": {"taskId": "NOT-12"},
}
REQUEST_DEMAND = {
    **REQUEST,
    "base": BASE,
    "promise": {"kind": "demand", "id": "conventions-20261212-contracts-verification-shapes", "title": "Shapes",
                "criteria": ["A test receipt schema"]},
    "steps": {"test": False, "review": True},
    "correlation": {"demandId": "conventions-20261212-contracts-verification-shapes"},
}
REQUEST_CASES = [
    ("task, both steps", REQUEST, True),
    ("demand, review only, with base", REQUEST_DEMAND, True),
    ("tests only", mut(REQUEST, steps={"test": True, "review": False}), True),
    ("empty correlation", mut(REQUEST, correlation={}), True),
    ("plan exactly 20000 chars", mut(REQUEST, promise={**REQUEST["promise"], "plan": "p" * 20000}), True),
    ("neither step asked", mut(REQUEST, steps={"test": False, "review": False}), False),
    ("steps missing review", mut(REQUEST, steps={"test": True}), False),
    ("plan over 20000 chars", mut(REQUEST, promise={**REQUEST["promise"], "plan": "p" * 20001}), False),
    ("key too short", mut(REQUEST, key="short"), False),
    ("key with a space", mut(REQUEST, key="has a space in it"), False),
    ("carries a command", mut(REQUEST, command=["mvn", "test"]), False),
    ("carries a prompt", mut(REQUEST, prompt="review this"), False),
    ("carries a model", mut(REQUEST, model="claude-opus-5-5"), False),
    ("missing correlation", without(REQUEST, "correlation"), False),
    ("missing promise title", mut(REQUEST, promise=without(REQUEST["promise"], "title")), False),
    ("criteria not an array", mut(REQUEST, promise={**REQUEST["promise"], "criteria": "all of them"}), False),
    ("empty criterion string", mut(REQUEST, promise={**REQUEST["promise"], "criteria": [""]}), False),
    ("promise kind outside enum", mut(REQUEST, promise={**REQUEST["promise"], "kind": "epic"}), False),
    ("demandId malformed", mut(REQUEST, correlation={"demandId": "Not A Demand"}), False),
    ("short commit", mut(REQUEST, commit="abc1234"), False),
    ("repository uppercase", mut(REQUEST, repository="Note-Taker"), False),
]

# --- verification result ------------------------------------------------------------------------

OUTCOME_PASS = {"tests": "passed", "criteriaFailed": 0, "blocking": 0, "advisory": 1,
                "recordValid": True, "workspaceUntouched": True, "pass": True}
RESULT_FINISHED_PASS = {
    "key": REQUEST["key"], "state": "finished", "repository": "note-taker", "commit": COMMIT,
    "receipt": RECEIPT_PASSED, "record": RECORD_PASS, "reviewRunId": "run-77", "outcome": OUTCOME_PASS,
    "startedAt": "2026-12-12T10:00:00Z", "finishedAt": "2026-12-12T10:05:00Z",
}
RESULT_FINISHED_FAIL = {
    **RESULT_FINISHED_PASS,
    "receipt": RECEIPT_FAILED, "record": RECORD_FAIL,
    "outcome": {"tests": "failed", "criteriaFailed": 1, "blocking": 1, "advisory": 1,
                "recordValid": True, "workspaceUntouched": True, "pass": False},
    "reason": "Tests failed (exit 1), one criterion failed and one finding blocks.",
}
RESULT_TESTS_ONLY = {
    **RESULT_FINISHED_PASS, "record": None, "reviewRunId": None,
    "outcome": {"tests": "passed", "criteriaFailed": 0, "blocking": 0, "advisory": 0,
                "recordValid": True, "workspaceUntouched": True, "pass": True},
}
RESULT_REVIEW_ONLY = {
    **RESULT_FINISHED_PASS, "receipt": None,
    "outcome": {**OUTCOME_PASS, "tests": "skipped"},
}
RESULT_QUEUED = {
    "key": REQUEST["key"], "state": "queued", "repository": "note-taker", "commit": COMMIT,
    "receipt": None, "record": None, "reviewRunId": None, "outcome": None, "startedAt": None, "finishedAt": None,
}
RESULT_RUNNING = {**RESULT_QUEUED, "state": "running", "receipt": RECEIPT_PASSED, "startedAt": "2026-12-12T10:00:00Z"}
RESULT_FAILED = {**RESULT_QUEUED, "state": "failed", "reason": "The clean export could not be made.",
                 "startedAt": "2026-12-12T10:00:00Z", "finishedAt": "2026-12-12T10:00:02Z"}


def outcome(**changes) -> dict:
    return {**OUTCOME_PASS, **changes}


def fin(**changes) -> dict:
    return {**RESULT_FINISHED_PASS, **changes}


RESULT_CASES = [
    ("finished, pass", RESULT_FINISHED_PASS, True),
    ("finished, not passed, with reason", RESULT_FINISHED_FAIL, True),
    ("finished, tests only", RESULT_TESTS_ONLY, True),
    ("finished, review only (tests skipped)", RESULT_REVIEW_ONLY, True),
    ("queued", RESULT_QUEUED, True),
    ("running with a receipt", RESULT_RUNNING, True),
    ("failed with reason", RESULT_FAILED, True),
    ("finished, pass false for an invalid record", fin(outcome=outcome(recordValid=False, **{"pass": False}), record=None, reason="The record did not validate."), True),
    ("finished with null outcome", fin(outcome=None), False),
    ("queued with an outcome", mut(RESULT_QUEUED, outcome=OUTCOME_PASS), False),
    ("failed without reason", without(RESULT_FAILED, "reason"), False),
    ("failed with an outcome", mut(RESULT_FAILED, outcome=OUTCOME_PASS), False),
    ("pass false without reason", fin(outcome=outcome(**{"pass": False})), False),
    ("pass true with tests failed", fin(outcome=outcome(tests="failed")), False),
    ("pass true with tests not-declared", fin(outcome=outcome(tests="not-declared")), False),
    ("pass true with tests could-not-run", fin(outcome=outcome(tests="could-not-run")), False),
    ("pass true with an invalid record", fin(outcome=outcome(recordValid=False)), False),
    ("pass true with a touched workspace", fin(outcome=outcome(workspaceUntouched=False)), False),
    ("pass true with a failed criterion", fin(outcome=outcome(criteriaFailed=1)), False),
    ("pass true with a blocking finding", fin(outcome=outcome(blocking=1)), False),
    ("tests outside enum", fin(outcome=outcome(tests="green")), False),
    ("outcome missing recordValid", fin(outcome=without(OUTCOME_PASS, "recordValid")), False),
    ("negative count", fin(outcome=outcome(blocking=-1)), False),
    ("state outside enum", mut(RESULT_QUEUED, state="done"), False),
    ("embedded receipt must be a valid receipt", fin(receipt=mut(RECEIPT_PASSED, exitCode=1)), False),
    ("embedded record must be a valid record", fin(record=without(RECORD_PASS, "reviewer")), False),
    ("missing receipt key", without(RESULT_QUEUED, "receipt"), False),
    ("extra property", mut(RESULT_QUEUED, verdict="ok"), False),
]

# --- launcher checks-read answer ----------------------------------------------------------------

CHECKS_GREEN = {
    "app": "note-taker", "repository": "elmoul/note-taker", "commit": COMMIT, "forge": "github", "readable": True,
    "required": [
        {"name": "Backend CI", "state": "success", "url": "https://github.com/elmoul/note-taker/actions/runs/1"},
        {"name": "Frontend CI", "state": "success", "summary": "42 passed"},
    ],
    "allGreen": True, "anyPending": False, "observedAt": "2026-12-12T10:00:00Z",
}
CHECKS_PENDING = {**CHECKS_GREEN, "required": [{"name": "Backend CI", "state": "pending"}, {"name": "Frontend CI", "state": "success"}],
                  "allGreen": False, "anyPending": True}
CHECKS_ONLY_SKIPPED = {**CHECKS_GREEN, "required": [{"name": "Backend CI", "state": "skipped"}], "allGreen": False}
CHECKS_RED = {**CHECKS_GREEN, "required": [{"name": "Backend CI", "state": "failure"}, {"name": "Frontend CI", "state": "missing"},
                                           {"name": "Sonar", "state": "cancelled"}], "allGreen": False}
CHECKS_UNSUPPORTED = {**CHECKS_GREEN, "forge": "gitlab", "readable": False, "reason": "forge-unsupported",
                      "required": [], "allGreen": False, "anyPending": False}

CHECKS_CASES = [
    ("all green", CHECKS_GREEN, True),
    ("one pending", CHECKS_PENDING, True),
    ("only skipped is not green", CHECKS_ONLY_SKIPPED, True),
    ("failure, missing and cancelled", CHECKS_RED, True),
    ("forge-unsupported, not readable", CHECKS_UNSUPPORTED, True),
    ("allGreen with a skipped check", mut(CHECKS_ONLY_SKIPPED, allGreen=True), False),
    ("allGreen with a pending check", mut(CHECKS_PENDING, allGreen=True), False),
    ("allGreen with no required checks", mut(CHECKS_GREEN, required=[]), False),
    ("allGreen when not readable", mut(CHECKS_UNSUPPORTED, allGreen=True), False),
    ("not readable without reason", without(CHECKS_UNSUPPORTED, "reason"), False),
    ("not readable but lists checks", mut(CHECKS_UNSUPPORTED, required=[{"name": "CI", "state": "success"}]), False),
    ("not readable but anyPending", mut(CHECKS_UNSUPPORTED, anyPending=True), False),
    ("check state outside enum", mut(CHECKS_GREEN, required=[{"name": "CI", "state": "neutral"}]), False),
    ("check without name", mut(CHECKS_GREEN, required=[{"state": "success"}]), False),
    ("check with extra property", mut(CHECKS_GREEN, required=[{"name": "CI", "state": "success", "id": 1}]), False),
    ("short commit", mut(CHECKS_GREEN, commit="abc1234"), False),
    ("missing observedAt", without(CHECKS_GREEN, "observedAt"), False),
    ("missing forge", without(CHECKS_GREEN, "forge"), False),
]

SETS = [
    (RUNNER, "verification.test-receipt.json", RECEIPT_CASES),
    (RUNNER, "verification.record.json", RECORD_CASES),
    (RUNNER, "verification.request.json", REQUEST_CASES),
    (RUNNER, "verification.result.json", RESULT_CASES),
    (LAUNCHER, "checks.read-result.json", CHECKS_CASES),
]


def check_descriptions() -> list[str]:
    """The descriptions carry the rules the demand asks to be stated; keep them from drifting out."""
    failures = []
    receipt = load(RUNNER, "verification.test-receipt.json")["description"]
    for phrase in ("exit code 0 within the time limit, nothing else",):
        if phrase not in receipt:
            failures.append(f"test-receipt description lost: {phrase}")
    result = load(RUNNER, "verification.result.json")["description"]
    for phrase in ("tests passed or were not asked", "recordValid", "workspaceUntouched", "checked-failed", "blocking"):
        if phrase not in result:
            failures.append(f"result description lost: {phrase}")
    checks = load(LAUNCHER, "checks.read-result.json")["description"]
    for phrase in ("only skipped is not green", "merge-pull-request.js", "forge-unsupported"):
        if phrase not in checks:
            failures.append(f"checks-read description lost: {phrase}")
    request = load(RUNNER, "verification.request.json")["properties"]
    if set(request) & {"command", "prompt", "model"}:
        failures.append("request must carry no command, prompt or model")
    return failures


def check_finding_id() -> list[str]:
    a = finding_id("a.java", "rule-x", "s")
    return [] if a == finding_id("a.java", "rule-x", "s") and a != finding_id("b.java", "rule-x", "s") else ["finding id is not stable"]


def check_bindings() -> list[str]:
    """Round-trip the good fixtures through the generated Python models."""
    sys.path.insert(0, str(ROOT / "gen" / "python"))
    from platform_contracts.agent_runner import (
        verification_record,
        verification_request,
        verification_result,
        verification_test_receipt,
    )
    from platform_contracts.launcher import checks_read_result

    models = {
        "verification.test-receipt.json": verification_test_receipt.TestReceipt,
        "verification.record.json": verification_record.VerificationRecord,
        "verification.request.json": verification_request.VerificationRequest,
        "verification.result.json": verification_result.VerificationResult,
        "checks.read-result.json": checks_read_result.ChecksReadResult,
    }
    failures = []
    for _, name, cases in SETS:
        for label, doc, ok in cases:
            if not ok:
                continue
            try:
                obj = models[name].model_validate(doc)
                again = models[name].model_validate_json(obj.model_dump_json(by_alias=True))
                assert again == obj
            except Exception as exc:  # noqa: BLE001
                failures.append(f"binding {name} / {label}: {exc}")
    return failures


def main() -> int:
    reg = registry()
    failures = []
    total = 0
    for directory, name, cases in SETS:
        schema = load(directory, name)
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, registry=reg, format_checker=FormatChecker())
        for label, doc, expect_valid in cases:
            total += 1
            errors = list(validator.iter_errors(doc))
            if expect_valid and errors:
                failures.append(f"{name} / {label}: expected valid, got {errors[0].message[:140]}")
            if not expect_valid and not errors:
                failures.append(f"{name} / {label}: expected INVALID fixture to be rejected")
    failures += check_descriptions()
    failures += check_finding_id()
    failures += check_bindings()
    for f in failures:
        print("FAIL ", f)
    print(f"{total} schema cases, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
