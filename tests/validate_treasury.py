"""
Schema-level validation for treasury/kill-switch.status, the answer of GET /treasury/admin/kill-switch
(demand ai-gateway-20261227-contracts-kill-switch-status). Valid answers also round-trip through the
Python binding.

Run: python tests/validate_treasury.py
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.treasury.kill_switch_status import TreasuryKillSwitchStatus  # noqa: E402

SCHEMA = json.loads((ROOT / "schemas" / "treasury" / "kill-switch.status.json").read_text("utf-8"))

VALID = {
    "on, with a reason": {"data": {"active": True, "reason": "spend runaway"}, "error": None},
    "off, as treasury sends it": {"data": {"active": False, "reason": None}, "error": None},
    "no reason and no error member": {"data": {"active": False}},
    "members added later": {"data": {"active": True, "since": "x"}, "trace": "y"},
}
INVALID = {
    "no data": {"error": None},
    "data null": {"data": None, "error": "boom"},
    "no active": {"data": {"reason": None}},
    "active null": {"data": {"active": None}},
    "active as text": {"data": {"active": "false"}},
    "reason as number": {"data": {"active": True, "reason": 1}},
    "not in the envelope": {"active": True, "reason": None},
}


def main() -> int:
    Draft202012Validator.check_schema(SCHEMA)
    validator = Draft202012Validator(SCHEMA)
    failures = 0
    for name, answer in VALID.items():
        errors = list(validator.iter_errors(answer))
        if errors:
            failures += 1
            print(f"FAIL  valid '{name}' refused: {errors[0].message}")
            continue
        parsed = TreasuryKillSwitchStatus.model_validate(answer)
        if parsed.data.active is not answer["data"]["active"] or parsed.data.reason != answer["data"].get("reason"):
            failures += 1
            print(f"FAIL  valid '{name}' changed in the Python binding")
    for name, answer in INVALID.items():
        if validator.is_valid(answer):
            failures += 1
            print(f"FAIL  invalid '{name}' accepted")
    print(f"{len(VALID) + len(INVALID)} kill-switch cases, {failures} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
