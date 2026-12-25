"""
Schema-level validation for the review login (demand conventions-20261225-contracts-review-login):
launcher/review-login and the `review-login` sign-in mode of agent-runner/verification.request.

Fixtures (also the examples): tests/fixtures/review-login/<shape>/valid-*.json must pass and
invalid-*.json must be rejected. Valid fixtures also round-trip through the Python bindings.
Run: python tests/validate_review_login.py
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures" / "review-login"
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.agent_runner.verification_request import VerificationRequest  # noqa: E402
from platform_contracts.launcher.review_login import LauncherReviewLogin  # noqa: E402

GROUPS = {
    "review-login": ("launcher/review-login.json", LauncherReviewLogin),
    "verification-request": ("agent-runner/verification.request.json", VerificationRequest),
}
PHRASES = {
    "review-login": ("demo data on this PC", "never a real account's", "development or production site"),
    "verification-request": ("never carries a password", "replayed by its `key`", "`none` and `review-login` refuse it"),
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    failures, total = [], 0
    for group, (rel, model) in GROUPS.items():
        schema = load(ROOT / "schemas" / rel)
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        failures += [f"{group}: description lost: {p}" for p in PHRASES[group] if p not in schema["description"]]
        files = sorted((FIXTURES / group).glob("*.json"))
        assert any(f.name.startswith("valid-") for f in files) and any(f.name.startswith("invalid-") for f in files), group
        for f in files:
            assert f.name.startswith(("valid-", "invalid-")), f.name
            doc, total = load(f), total + 1
            valid = validator.is_valid(doc)
            if valid != f.name.startswith("valid-"):
                failures.append(f"{group}/{f.name}: schema {'accepted' if valid else 'rejected'} it")
            elif valid:
                back = model.model_validate(doc).model_dump(mode="json", exclude_unset=True)
                if back != doc:
                    failures.append(f"{group}/{f.name}: binding round-trip changed it")
    for f in failures:
        print("FAIL ", f)
    print(f"{total} review-login cases, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
