"""
Schema-level validation for connections to AI providers (demand conventions-20261230-contracts-ai-connection):
agent-runner/ai.connection, ai.sign-in, ai.sign-in-request and ai.sign-in-code.

Fixtures (also the examples): tests/fixtures/ai-connection/<shape>/valid-*.json must pass and
invalid-*.json must be rejected, each for its own reason. Valid fixtures also round-trip through the
Python bindings.
Run: python tests/validate_ai_connection.py
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from pydantic import ValidationError

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "schemas" / "agent-runner"
FIXTURES = ROOT / "tests" / "fixtures" / "ai-connection"
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.agent_runner.ai_connection import AiConnection  # noqa: E402
from platform_contracts.agent_runner.ai_sign_in import AiSignIn  # noqa: E402
from platform_contracts.agent_runner.ai_sign_in_code import AiSignInCode  # noqa: E402
from platform_contracts.agent_runner.ai_sign_in_request import AiSignInRequest  # noqa: E402

GROUPS = {
    "connection": ("ai.connection.json", AiConnection),
    "sign-in": ("ai.sign-in.json", AiSignIn),
    "request": ("ai.sign-in-request.json", AiSignInRequest),
    "code": ("ai.sign-in-code.json", AiSignInCode),
}
# Each invalid example must be refused for its own reason: (JSON path of the error, failing keyword).
REASONS = {
    "connection/invalid-root-extra-key.json": ("$", "additionalProperties"),
    "connection/invalid-root-without-id.json": ("$", "required"),
    "connection/invalid-root-without-runtime.json": ("$", "required"),
    "connection/invalid-root-without-program.json": ("$", "required"),
    "connection/invalid-root-without-state.json": ("$", "required"),
    "connection/invalid-root-without-reason.json": ("$", "required"),
    "connection/invalid-root-without-plan.json": ("$", "required"),
    "connection/invalid-root-without-endsAt.json": ("$", "required"),
    "connection/invalid-root-without-endsEarliestAt.json": ("$", "required"),
    "connection/invalid-root-without-checkedAt.json": ("$", "required"),
    "connection/invalid-root-without-models.json": ("$", "required"),
    "connection/invalid-root-without-usage.json": ("$", "required"),
    "connection/invalid-root-without-signInWays.json": ("$", "required"),
    "connection/invalid-id-enum.json": ("$.id", "enum"),
    "connection/invalid-runtime-type.json": ("$.runtime", "type"),
    "connection/invalid-runtime-empty.json": ("$.runtime", "minLength"),
    "connection/invalid-program-type.json": ("$.program", "type"),
    "connection/invalid-program-extra-key.json": ("$.program", "additionalProperties"),
    "connection/invalid-program-without-name.json": ("$.program", "required"),
    "connection/invalid-program-without-installed.json": ("$.program", "required"),
    "connection/invalid-program-without-version.json": ("$.program", "required"),
    "connection/invalid-program-name-type.json": ("$.program.name", "type"),
    "connection/invalid-program-name-empty.json": ("$.program.name", "minLength"),
    "connection/invalid-program-installed-type.json": ("$.program.installed", "type"),
    "connection/invalid-program-version-type.json": ("$.program.version", "type"),
    "connection/invalid-state-enum.json": ("$.state", "enum"),
    "connection/invalid-reason-type.json": ("$.reason", "type"),
    "connection/invalid-plan-type.json": ("$.plan", "type"),
    "connection/invalid-endsAt-type.json": ("$.endsAt", "type"),
    "connection/invalid-endsAt-not-a-time.json": ("$.endsAt", "format"),
    "connection/invalid-endsEarliestAt-type.json": ("$.endsEarliestAt", "type"),
    "connection/invalid-endsEarliestAt-not-a-time.json": ("$.endsEarliestAt", "format"),
    "connection/invalid-checkedAt-type.json": ("$.checkedAt", "type"),
    "connection/invalid-checkedAt-not-a-time.json": ("$.checkedAt", "format"),
    "connection/invalid-models-type.json": ("$.models", "type"),
    "connection/invalid-models-0-type.json": ("$.models[0]", "type"),
    "connection/invalid-models-0-extra-key.json": ("$.models[0]", "additionalProperties"),
    "connection/invalid-models-0-without-id.json": ("$.models[0]", "required"),
    "connection/invalid-models-0-without-label.json": ("$.models[0]", "required"),
    "connection/invalid-models-0-without-efforts.json": ("$.models[0]", "required"),
    "connection/invalid-models-0-without-defaultEffort.json": ("$.models[0]", "required"),
    "connection/invalid-models-0-without-isDefault.json": ("$.models[0]", "required"),
    "connection/invalid-models-0-id-type.json": ("$.models[0].id", "type"),
    "connection/invalid-models-0-id-empty.json": ("$.models[0].id", "minLength"),
    "connection/invalid-models-0-label-type.json": ("$.models[0].label", "type"),
    "connection/invalid-models-0-label-empty.json": ("$.models[0].label", "minLength"),
    "connection/invalid-models-0-efforts-type.json": ("$.models[0].efforts", "type"),
    "connection/invalid-models-0-efforts-0-type.json": ("$.models[0].efforts[0]", "type"),
    "connection/invalid-models-0-efforts-0-empty.json": ("$.models[0].efforts[0]", "minLength"),
    "connection/invalid-models-0-defaultEffort-type.json": ("$.models[0].defaultEffort", "type"),
    "connection/invalid-models-0-isDefault-type.json": ("$.models[0].isDefault", "type"),
    "connection/invalid-usage-type.json": ("$.usage", "type"),
    "connection/invalid-usage-extra-key.json": ("$.usage", "additionalProperties"),
    "connection/invalid-usage-without-usedPercent.json": ("$.usage", "required"),
    "connection/invalid-usage-without-windowMinutes.json": ("$.usage", "required"),
    "connection/invalid-usage-without-resetsAt.json": ("$.usage", "required"),
    "connection/invalid-usage-without-limitReached.json": ("$.usage", "required"),
    "connection/invalid-usage-usedPercent-type.json": ("$.usage.usedPercent", "type"),
    "connection/invalid-usage-usedPercent-below-minimum.json": ("$.usage.usedPercent", "minimum"),
    "connection/invalid-usage-windowMinutes-type.json": ("$.usage.windowMinutes", "type"),
    "connection/invalid-usage-windowMinutes-below-minimum.json": ("$.usage.windowMinutes", "minimum"),
    "connection/invalid-usage-resetsAt-type.json": ("$.usage.resetsAt", "type"),
    "connection/invalid-usage-resetsAt-not-a-time.json": ("$.usage.resetsAt", "format"),
    "connection/invalid-usage-limitReached-type.json": ("$.usage.limitReached", "type"),
    "connection/invalid-signInWays-type.json": ("$.signInWays", "type"),
    "connection/invalid-signInWays-0-enum.json": ("$.signInWays[0]", "enum"),
    "sign-in/invalid-root-extra-key.json": ("$", "additionalProperties"),
    "sign-in/invalid-root-without-id.json": ("$", "required"),
    "sign-in/invalid-root-without-connection.json": ("$", "required"),
    "sign-in/invalid-root-without-way.json": ("$", "required"),
    "sign-in/invalid-root-without-state.json": ("$", "required"),
    "sign-in/invalid-root-without-url.json": ("$", "required"),
    "sign-in/invalid-root-without-userCode.json": ("$", "required"),
    "sign-in/invalid-root-without-takesCode.json": ("$", "required"),
    "sign-in/invalid-root-without-startedAt.json": ("$", "required"),
    "sign-in/invalid-root-without-endsAt.json": ("$", "required"),
    "sign-in/invalid-root-without-error.json": ("$", "required"),
    "sign-in/invalid-id-type.json": ("$.id", "type"),
    "sign-in/invalid-id-empty.json": ("$.id", "minLength"),
    "sign-in/invalid-connection-enum.json": ("$.connection", "enum"),
    "sign-in/invalid-way-enum.json": ("$.way", "enum"),
    "sign-in/invalid-state-enum.json": ("$.state", "enum"),
    "sign-in/invalid-url-type.json": ("$.url", "type"),
    "sign-in/invalid-userCode-type.json": ("$.userCode", "type"),
    "sign-in/invalid-takesCode-type.json": ("$.takesCode", "type"),
    "sign-in/invalid-startedAt-type.json": ("$.startedAt", "type"),
    "sign-in/invalid-startedAt-not-a-time.json": ("$.startedAt", "format"),
    "sign-in/invalid-endsAt-type.json": ("$.endsAt", "type"),
    "sign-in/invalid-endsAt-not-a-time.json": ("$.endsAt", "format"),
    "sign-in/invalid-error-type.json": ("$.error", "type"),
    "request/invalid-root-extra-key.json": ("$", "additionalProperties"),
    "request/invalid-root-without-way.json": ("$", "required"),
    "request/invalid-way-enum.json": ("$.way", "enum"),
    "code/invalid-root-extra-key.json": ("$", "additionalProperties"),
    "code/invalid-root-without-code.json": ("$", "required"),
    "code/invalid-code-type.json": ("$.code", "type"),
    "code/invalid-code-empty.json": ("$.code", "minLength"),
    "code/invalid-code-too-long.json": ("$.code", "maxLength"),
}
NEVER_KEPT = {"ai.sign-in.json": ("url", "userCode"), "ai.sign-in-code.json": ("code",)}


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
    print(f"{len(seen)} ai-connection cases, {len(failures)} failures"
          + ("" if timed else " (date-time checked by the binding only)"))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
