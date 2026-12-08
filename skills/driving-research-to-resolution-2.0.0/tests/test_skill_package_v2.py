from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_skill_declares_continuous_execution_and_real_stop_conditions() -> None:
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert "CONTINUOUS EXECUTION" in text
    assert "Do not stop after" in text
    assert "superpowers:subagent-driven-development" in text
    assert "superpowers:systematic-debugging" in text
    assert "run-until-blocked" in text
    assert "ACTION_REQUIRED" in text


def test_expected_v2_files_exist() -> None:
    required = [
        "controller/research_controller.py",
        "controller/transition_engine.py",
        "controller/process_manager.py",
        "controller/execution_ledger.py",
        "controller/artifact_validator.py",
        "controller/gate_runner.py",
        "controller/project_adapter.py",
        "controller/cli.py",
        "templates/project-adapter.yaml",
        "templates/research-state.yaml",
        "templates/execution-ledger.json",
        "scripts/init-research",
        "scripts/resume-research",
        "scripts/run-until-blocked",
        "scripts/complete-agent-action",
        "prompts/scientific-adjudicator.md",
    ]
    for rel in required:
        assert (ROOT / rel).is_file(), rel
