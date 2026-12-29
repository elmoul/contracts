"""
Schema-level validation for app/usage.event: the optional `runId`, `cacheWriteTokens` and
`cacheReadTokens` (demand conventions-20261229-contracts-usage-event-says-the-run-and-the-kept-text).

Fixtures (also the examples): tests/fixtures/usage-event/valid-*.json must pass and invalid-*.json must
be rejected, each for its own reason, by the schema and by the Python binding. Valid fixtures also
round-trip through the Python binding.
Run: python tests/validate_usage_event.py
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from pydantic import ValidationError

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures" / "usage-event"
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.app.usage_event import UsageEvent  # noqa: E402

SCHEMA = json.loads((ROOT / "schemas" / "app" / "usage.event.json").read_text(encoding="utf-8"))
NEW_FIELDS = ("runId", "cacheWriteTokens", "cacheReadTokens")
# What an event had to have before the new fields; it must not grow, or events valid then are refused.
REQUIRED = ["eventId", "appId", "userId", "provider", "model", "tokensIn", "tokensOut", "computedCost", "timestamp"]
VALID = {"valid-without-run-and-cache.json", "valid-with-run-and-cache.json", "valid-cache-zero.json"}
# Each invalid example must be refused for its own reason: (JSON path of the error, failing keyword).
REASONS = {
    "invalid-cache-write-negative.json": ("$.cacheWriteTokens", "minimum"),
    "invalid-cache-read-negative.json": ("$.cacheReadTokens", "minimum"),
    "invalid-cache-read-fraction.json": ("$.cacheReadTokens", "type"),
    "invalid-run-id-empty.json": ("$.runId", "minLength"),
    "invalid-unknown-field.json": ("$", "additionalProperties"),
}


def main():
    failures = []
    Draft202012Validator.check_schema(SCHEMA)
    validator = Draft202012Validator(SCHEMA, format_checker=FormatChecker())
    seen = {f.name: json.loads(f.read_text(encoding="utf-8")) for f in sorted(FIXTURES.glob("*.json"))}
    for name, doc in seen.items():
        errors = [(e.json_path, e.validator) for e in validator.iter_errors(doc)]
        try:
            event = UsageEvent.model_validate(doc)
        except ValidationError:
            event = None
        if name.startswith("valid-"):
            if errors:
                failures.append(f"{name}: refused: {errors}")
            if event is None:
                failures.append(f"{name}: refused by the binding")
                continue
            again = json.loads(event.model_dump_json(exclude_none=True))
            if again != doc:
                failures.append(f"{name}: binding round-trip changed it: {again}")
        else:
            if errors != [REASONS.get(name)]:
                failures.append(f"{name}: expected {REASONS.get(name)}, got {errors}")
            if event is not None:
                failures.append(f"{name}: accepted by the binding")
    failures += [f"{name}: example is missing" for name in sorted((VALID | set(REASONS)) - set(seen))]

    if SCHEMA["required"] != REQUIRED:
        failures.append(f"required changed: {SCHEMA['required']}")
    for field in NEW_FIELDS:
        if field not in SCHEMA["properties"]:
            failures.append(f"{field} is not in the schema")

    for f in failures:
        print("FAIL ", f)
    print(f"{len(seen)} usage-event cases, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
