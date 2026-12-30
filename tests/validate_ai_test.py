"""
Schema-level validation for a test of one provider and one model (demand
conventions-20261230-contracts-ai-test-of-a-model): agent-runner/ai.test-request and ai.test.

Fixtures (also the examples): tests/fixtures/ai-test/<shape>/valid-*.json must pass and
invalid-*.json must be rejected, each for its own reason. Valid fixtures also round-trip through the
Python bindings.
Run: python tests/validate_ai_test.py
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from pydantic import ValidationError

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "schemas" / "agent-runner"
FIXTURES = ROOT / "tests" / "fixtures" / "ai-test"
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.agent_runner.ai_test import AiTest  # noqa: E402
from platform_contracts.agent_runner.ai_test_request import AiTestRequest  # noqa: E402

GROUPS = {
    "test": ("ai.test.json", AiTest),
    "request": ("ai.test-request.json", AiTestRequest),
}
# Each invalid example must be refused for its own reason: (JSON path of the error, failing keyword).
REASONS = {
    "request/invalid-root-extra-key.json": ("$", "additionalProperties"),
    "request/invalid-root-without-model.json": ("$", "required"),
    "request/invalid-root-without-effort.json": ("$", "required"),
    "request/invalid-root-without-message.json": ("$", "required"),
    "test/invalid-root-extra-key.json": ("$", "additionalProperties"),
    "test/invalid-root-without-id.json": ("$", "required"),
    "test/invalid-root-without-runtime.json": ("$", "required"),
    "test/invalid-root-without-model.json": ("$", "required"),
    "test/invalid-root-without-effort.json": ("$", "required"),
    "test/invalid-root-without-modelUsed.json": ("$", "required"),
    "test/invalid-root-without-state.json": ("$", "required"),
    "test/invalid-root-without-answer.json": ("$", "required"),
    "test/invalid-root-without-answerCut.json": ("$", "required"),
    "test/invalid-root-without-error.json": ("$", "required"),
    "test/invalid-root-without-reason.json": ("$", "required"),
    "test/invalid-root-without-startedAt.json": ("$", "required"),
    "test/invalid-root-without-endedAt.json": ("$", "required"),
    "test/invalid-root-without-durationMs.json": ("$", "required"),
    "test/invalid-root-without-tokensIn.json": ("$", "required"),
    "test/invalid-root-without-tokensOut.json": ("$", "required"),
    "request/invalid-model-type.json": ("$.model", "type"),
    "request/invalid-model-empty.json": ("$.model", "minLength"),
    "request/invalid-effort-type.json": ("$.effort", "type"),
    "request/invalid-effort-empty.json": ("$.effort", "minLength"),
    "request/invalid-message-type.json": ("$.message", "type"),
    "request/invalid-message-empty.json": ("$.message", "minLength"),
    "request/invalid-message-too-long.json": ("$.message", "maxLength"),
    "test/invalid-id-type.json": ("$.id", "type"),
    "test/invalid-id-empty.json": ("$.id", "minLength"),
    "test/invalid-runtime-type.json": ("$.runtime", "type"),
    "test/invalid-runtime-empty.json": ("$.runtime", "minLength"),
    "test/invalid-model-type.json": ("$.model", "type"),
    "test/invalid-model-empty.json": ("$.model", "minLength"),
    "test/invalid-effort-type.json": ("$.effort", "type"),
    "test/invalid-effort-empty.json": ("$.effort", "minLength"),
    "test/invalid-modelUsed-type.json": ("$.modelUsed", "type"),
    "test/invalid-modelUsed-empty.json": ("$.modelUsed", "minLength"),
    "test/invalid-state-enum.json": ("$.state", "enum"),
    "test/invalid-answer-type.json": ("$.answer", "type"),
    "test/invalid-answer-too-long.json": ("$.answer", "maxLength"),
    "test/invalid-answerCut-type.json": ("$.answerCut", "type"),
    "test/invalid-error-type.json": ("$.error", "type"),
    "test/invalid-reason-enum.json": ("$.reason", "enum"),
    "test/invalid-startedAt-type.json": ("$.startedAt", "type"),
    "test/invalid-startedAt-not-a-time.json": ("$.startedAt", "format"),
    "test/invalid-endedAt-type.json": ("$.endedAt", "type"),
    "test/invalid-endedAt-not-a-time.json": ("$.endedAt", "format"),
    "test/invalid-durationMs-type.json": ("$.durationMs", "type"),
    "test/invalid-durationMs-below-minimum.json": ("$.durationMs", "minimum"),
    "test/invalid-tokensIn-type.json": ("$.tokensIn", "type"),
    "test/invalid-tokensIn-below-minimum.json": ("$.tokensIn", "minimum"),
    "test/invalid-tokensOut-type.json": ("$.tokensOut", "type"),
    "test/invalid-tokensOut-below-minimum.json": ("$.tokensOut", "minimum"),
    "test/invalid-answer-while-running.json": ("$.answer", "type"),
    "test/invalid-answer-when-failed.json": ("$.answer", "type"),
    "test/invalid-error-when-answered.json": ("$.error", "type"),
    "test/invalid-reason-when-expired.json": ("$.reason", "type"),
}
NEVER_KEPT = {"ai.test.json": ("answer",), "ai.test-request.json": ("message",)}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    failures, seen = [], set()
    # date-time is only checked when the optional checker is installed.
    timed = "date-time" in FormatChecker().checkers
    for group, (name, model) in GROUPS.items():
        schema = load(SCHEMAS / name)
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for f in sorted((FIXTURES / group).glob("*.json")):
            key, doc = f"{group}/{f.name}", load(f)
            seen.add(key)
            errors = [(e.json_path, e.validator) for e in validator.iter_errors(doc)]
            if f.name.startswith("valid-"):
                if errors:
                    failures.append(f"{key}: refused: {errors}")
                    continue
                again = model.model_validate(doc).model_dump_json(by_alias=True, exclude_unset=True)
                if json.loads(again) != doc:
                    failures.append(f"{key}: binding round-trip changed it")
            elif key in REASONS and REASONS[key][1] == "format" and not timed:
                # jsonschema cannot check it here, so the Python binding must refuse it.
                try:
                    model.model_validate(doc)
                    failures.append(f"{key}: the binding took it")
                except ValidationError:
                    pass
            elif errors != [REASONS.get(key)]:
                failures.append(f"{key}: expected {REASONS.get(key)}, got {errors}")
        states = schema["properties"].get("state", {}).get("enum", [])
        failures += [f"{group}: no valid example for {s}" for s in states
                     if f"{group}/valid-{s}.json" not in seen]
    failures += [f"{key}: example is missing" for key in sorted(set(REASONS) - seen)]

    for name, keys in NEVER_KEPT.items():
        properties = load(SCHEMAS / name)["properties"]
        failures += [f"{name} {k}: must say it is never logged or stored" for k in keys
                     if "Never logged, never stored" not in properties[k]["description"]]

    for f in failures:
        print("FAIL ", f)
    print(f"{len(seen)} ai-test cases, {len(failures)} failures"
          + ("" if timed else " (date-time checked by the binding only)"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
