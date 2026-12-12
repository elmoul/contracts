"""
Schema-level validation for schemas/control-plane/hexagon.commands.json (hexagon.commands/1), the optional
hexagon.yaml a hexagon carries at its root to declare its test command (demand
conventions-20261212-contracts-hexagon-commands).

Fixtures: tests/fixtures/hexagon-commands/valid-*.yaml must pass, invalid-*.yaml must be rejected. Also
round-trips the valid fixtures through the generated Python binding.
Run: python tests/validate_hexagon_commands.py
"""
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures" / "hexagon-commands"
SCHEMA = json.loads((ROOT / "schemas" / "control-plane" / "hexagon.commands.json").read_text(encoding="utf-8"))
APP = json.loads((ROOT / "schemas" / "app" / "descriptor.json").read_text(encoding="utf-8"))

sys.path.insert(0, str(ROOT / "gen" / "python"))


def main():
    Draft202012Validator.check_schema(SCHEMA)
    validator = Draft202012Validator(SCHEMA)
    desc = SCHEMA["description"]
    for phrase in ("ROOT of a clean export", "no shell", "scrubbed environment", "no secret", "no forge credential",
                   "Exit code 0 within the time limit", "600000", "not-declared", "a gap and never a pass",
                   "agent-runner reads this file at the commit under test", "`HEXAGON.md` stays unchanged"):
        assert phrase in desc, f"description must state: {phrase}"
    app_timeout = APP["properties"]["commands"]["properties"]["testTimeoutMs"]
    timeout = SCHEMA["properties"]["commands"]["properties"]["testTimeoutMs"]
    assert (timeout["type"], timeout["minimum"], timeout["default"]) == (app_timeout["type"], app_timeout["minimum"], app_timeout["default"])
    assert SCHEMA["required"] == ["schema"] and SCHEMA["additionalProperties"] is False
    assert SCHEMA["properties"]["commands"]["additionalProperties"] is False

    from platform_contracts.control_plane.hexagon_commands import HexagonCommands

    files = sorted(FIXTURES.glob("*.yaml"))
    assert any(f.name.startswith("valid-") for f in files) and any(f.name.startswith("invalid-") for f in files)
    for f in files:
        doc = yaml.safe_load(f.read_text(encoding="utf-8"))
        errs = list(validator.iter_errors(doc))
        if f.name.startswith("valid-"):
            assert not errs, f"{f.name}: expected valid, got {[e.message for e in errs]}"
            HexagonCommands.model_validate(doc)
            print(f"PASS  {f.name}")
        else:
            assert f.name.startswith("invalid-"), f.name
            assert errs, f"{f.name}: expected invalid, but document passed"
            print(f"PASS  {f.name} (rejected: {errs[0].message[:80]})")
    print(f"{len(files)} fixtures OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
