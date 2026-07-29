"""Validate runbook package structure."""
import json
import sys
from pathlib import Path

REQUIRED = [
    "00_start_here_decision_V02.md",
    "01_phase0_ai_sdd_setup_V02.md",
    "02_phase1_demo_development_V02.md",
    "templates/CLAUDE.md",
    "templates/claude_settings.json",
    "templates/openai_review_schema.json",
    "templates/gitignore.template",
    "templates/global.json.template",
    "templates/requirements.txt",
    "templates/env.template",
    "scripts/openai_review_runner_sample.py",
    "scripts/claude_api_batch_sample.py",
    "scripts/prepare_review_inputs.sh",
    "scripts/prepare_review_inputs.ps1",
    "checklists/HUMAN_REVIEW_CHECKLIST.md",
]


def main() -> None:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    missing = [p for p in REQUIRED if not (root / p).exists()]
    if missing:
        raise SystemExit("Missing required files: " + ", ".join(missing))
    json.loads((root / "templates/claude_settings.json").read_text(encoding="utf-8"))
    json.loads((root / "templates/openai_review_schema.json").read_text(encoding="utf-8"))
    print(f"Runbook package validation passed: {root}")


if __name__ == "__main__":
    main()
