"""
Runs every tests/validate_*.py schema validator plus check_state_event_sync.py,
in a fixed order, and stops at the first failure (nonzero exit).

Each script is independently runnable (`python tests/validate_x.py`); this is
the single entry point that runs the full Python-side contract suite in one
command, e.g. from CI (see .github/workflows/verify.yml).

Run: python tests/run_all.py
"""
import subprocess
import sys
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent

VALIDATORS = [
    "validate_ai_request.py",
    "validate_control_plane.py",
    "validate_connector.py",
    "validate_dimension_event.py",
    "validate_telemetry.py",
    "validate_state_event.py",
    "validate_demand.py",
    "validate_model_manifest.py",
    "validate_ai_job.py",
    "validate_research.py",
    "validate_stage_companion_turn.py",
    "validate_app_studio.py",
    "validate_factory.py",
    "validate_runner.py",
    "validate_demand_filing.py",
    "validate_ai_connection.py",
    "validate_ai_test.py",
    "validate_parked.py",
    "validate_command.py",
    "validate_delivery.py",
    "validate_app_descriptor.py",
    "validate_planner_brief.py",
    "validate_planner_project_delete.py",
    "validate_plan_run_dependency_check.py",
    "validate_setup_gate.py",
    "validate_brain.py",
    "validate_task_lessons.py",
    "validate_task_report.py",
    "validate_questions.py",
    "validate_conventions.py",
    "validate_shelf_lesson.py",
    "validate_verification.py",
    "validate_review_login.py",
    "validate_hexagon_commands.py",
    "validate_launcher_connection.py",
    "validate_launcher_setup.py",
    "validate_client_onboarding.py",
    "validate_client_run.py",
    "validate_planner_client_issues.py",
    "validate_release_record.py",
    "validate_observe.py",
    "validate_conception.py",
    "validate_treasury.py",
    "validate_usage_event.py",
    "validate_bindings.py",
    "check_state_event_sync.py",
]


def main() -> int:
    for name in VALIDATORS:
        script = TESTS_DIR / name
        print(f"=== {name} ===")
        result = subprocess.run([sys.executable, str(script)])
        if result.returncode != 0:
            print(f"FAIL  {name} (exit {result.returncode})")
            return result.returncode
    print("All validators passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
