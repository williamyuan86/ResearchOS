from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from controller.artifact_validator import ArtifactValidator
from controller.execution_ledger import ExecutionLedgerStore
from controller.gate_runner import GateRunner
from controller.project_adapter import ProjectAdapter
from controller.research_controller import ResearchController
from controller.state_io import load_yaml, save_yaml_atomic


def write_yaml(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, sort_keys=False), encoding="utf-8")


def base_adapter(root: Path) -> dict:
    return {
        "schema_version": "drtr-project-adapter-v2",
        "project": {"root": str(root)},
        "runtime": {"shell": "bash", "default_timeout_seconds": 20},
        "commands": {
            "produce": {
                "command": (
                    "python -c \"import json,pathlib; "
                    "p=pathlib.Path(r'{output_dir}'); p.mkdir(parents=True,exist_ok=True); "
                    "(p/'summary.json').write_text(json.dumps({'metrics':{'score':0.9}}))\""
                )
            },
            "fail": {"command": "python -c \"raise SystemExit(7)\""},
        },
        "result_contracts": {
            "summary": {
                "required_files": ["summary.json"],
                "json_files": {"summary.json": {"required_paths": ["metrics.score"]}},
            }
        },
        "gates": {
            "score_gate": {
                "all": [
                    {
                        "file": "summary.json",
                        "path": "metrics.score",
                        "op": ">=",
                        "value": 0.8,
                    }
                ]
            }
        },
        "controller": {"max_repair_rounds": 2, "poll_seconds": 0.02},
    }


def base_state(root: Path, workflow: list[dict]) -> dict:
    return {
        "schema_version": "drtr-v2",
        "research_id": "synthetic",
        "title": "Synthetic research",
        "core_question": "Does the synthetic intervention pass?",
        "hypothesis": "The generated score is at least 0.8.",
        "stage": "KILL_TEST",
        "terminal_status": None,
        "active_attempt": {
            "attempt_id": "attempt_001",
            "output_dir": str(root / "outputs" / "attempt_001"),
            "contract_path": str(root / "contracts" / "attempt_001.yaml"),
            "workflow": workflow,
        },
        "evidence": [],
        "stop_conditions": ["Reject if the frozen score gate fails."],
    }


def create_project(tmp_path: Path, workflow: list[dict]) -> tuple[Path, Path, Path]:
    adapter_path = tmp_path / "project-adapter.yaml"
    state_path = tmp_path / "research-state.yaml"
    ledger_path = tmp_path / "execution-ledger.json"
    write_yaml(adapter_path, base_adapter(tmp_path))
    write_yaml(state_path, base_state(tmp_path, workflow))
    return adapter_path, state_path, ledger_path


def test_atomic_yaml_roundtrip(tmp_path: Path) -> None:
    path = tmp_path / "state.yaml"
    save_yaml_atomic(path, {"a": {"b": 3}})
    assert load_yaml(path)["a"]["b"] == 3
    assert not path.with_suffix(path.suffix + ".tmp").exists()


def test_ledger_initialization_and_action_completion(tmp_path: Path) -> None:
    store = ExecutionLedgerStore(tmp_path / "ledger.json")
    ledger = store.initialize("r1")
    action = store.create_agent_action(
        ledger,
        attempt_id="a1",
        step_id="implement",
        role="implementer",
        required_skill="superpowers:subagent-driven-development",
        brief="Implement the experiment.",
    )
    store.save(ledger)
    loaded = store.load()
    assert loaded["pending_action"]["action_id"] == action["action_id"]
    store.complete_agent_action(loaded, action["action_id"], "DONE", {"commit": "abc"})
    store.save(loaded)
    final = store.load()
    assert final["pending_action"] is None
    assert final["agent_actions"][-1]["status"] == "DONE"


def test_artifact_validator_and_gate(tmp_path: Path) -> None:
    output = tmp_path / "out"
    output.mkdir()
    (output / "summary.json").write_text('{"metrics":{"score":0.9}}', encoding="utf-8")
    contract = base_adapter(tmp_path)["result_contracts"]["summary"]
    report = ArtifactValidator().validate(output, contract)
    assert report.valid
    gate = base_adapter(tmp_path)["gates"]["score_gate"]
    result = GateRunner().evaluate(output, gate)
    assert result.passed
    assert result.conditions[0]["actual"] == 0.9


def test_artifact_validator_reports_missing_json_path(tmp_path: Path) -> None:
    output = tmp_path / "out"
    output.mkdir()
    (output / "summary.json").write_text("{}", encoding="utf-8")
    contract = base_adapter(tmp_path)["result_contracts"]["summary"]
    report = ArtifactValidator().validate(output, contract)
    assert not report.valid
    assert "metrics.score" in " ".join(report.errors)


def test_adapter_renders_command_without_mutating_template(tmp_path: Path) -> None:
    data = base_adapter(tmp_path)
    path = tmp_path / "adapter.yaml"
    write_yaml(path, data)
    adapter = ProjectAdapter.load(path)
    rendered = adapter.render_command("produce", {"output_dir": "/tmp/example"})
    assert "/tmp/example" in rendered.command
    assert "{output_dir}" in data["commands"]["produce"]["command"]


def test_controller_runs_deterministic_workflow_to_success(tmp_path: Path) -> None:
    workflow = [
        {"id": "produce", "kind": "command", "command_key": "produce"},
        {"id": "validate", "kind": "artifact_validation", "contract_key": "summary"},
        {
            "id": "gate",
            "kind": "gate",
            "gate_key": "score_gate",
            "on_pass": {"terminal_status": "SUCCESS"},
            "on_fail": {"terminal_status": "HYPOTHESIS_REJECTED"},
        },
    ]
    adapter_path, state_path, ledger_path = create_project(tmp_path, workflow)
    controller = ResearchController.from_paths(state_path, ledger_path, adapter_path)
    result = controller.run_until_blocked(wait=True)
    assert result["status"] == "TERMINAL"
    assert load_yaml(state_path)["terminal_status"] == "SUCCESS"
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    assert ledger["current_step_index"] == 3
    assert len([h for h in ledger["history"] if h["event"] == "command_launched"]) == 1


def test_controller_emits_agent_action_and_resumes_without_user_checkpoint(tmp_path: Path) -> None:
    workflow = [
        {
            "id": "implement",
            "kind": "agent",
            "role": "implementer",
            "required_skill": "superpowers:subagent-driven-development",
            "brief": "Implement the frozen attempt.",
        },
        {"id": "produce", "kind": "command", "command_key": "produce"},
        {
            "id": "gate",
            "kind": "gate",
            "gate_key": "score_gate",
            "on_pass": {"terminal_status": "SUCCESS"},
            "on_fail": {"terminal_status": "HYPOTHESIS_REJECTED"},
        },
    ]
    adapter_path, state_path, ledger_path = create_project(tmp_path, workflow)
    controller = ResearchController.from_paths(state_path, ledger_path, adapter_path)
    first = controller.run_until_blocked(wait=True)
    assert first["status"] == "ACTION_REQUIRED"
    action_id = first["action"]["action_id"]
    controller.complete_agent_action(action_id, "DONE", {"commit": "abc"})
    second = controller.run_until_blocked(wait=True)
    assert second["status"] == "TERMINAL"
    assert load_yaml(state_path)["terminal_status"] == "SUCCESS"


def test_failed_command_requests_debugging_then_trips_circuit_breaker(tmp_path: Path) -> None:
    workflow = [{"id": "run", "kind": "command", "command_key": "fail"}]
    adapter_path, state_path, ledger_path = create_project(tmp_path, workflow)
    controller = ResearchController.from_paths(state_path, ledger_path, adapter_path)

    first = controller.run_until_blocked(wait=True)
    assert first["status"] == "ACTION_REQUIRED"
    assert first["action"]["required_skill"] == "superpowers:systematic-debugging"
    controller.complete_agent_action(first["action"]["action_id"], "DONE", {"repair": "attempted"})

    second = controller.run_until_blocked(wait=True)
    assert second["status"] == "ACTION_REQUIRED"
    controller.complete_agent_action(second["action"]["action_id"], "DONE", {"repair": "attempted-again"})

    third = controller.run_until_blocked(wait=True)
    assert third["status"] == "BLOCKED"
    assert "circuit breaker" in third["reason"].lower()


def test_attempt_output_path_cannot_change_after_ledger_initialization(tmp_path: Path) -> None:
    workflow = [{"id": "produce", "kind": "command", "command_key": "produce"}]
    adapter_path, state_path, ledger_path = create_project(tmp_path, workflow)
    controller = ResearchController.from_paths(state_path, ledger_path, adapter_path)
    controller.initialize()
    state = load_yaml(state_path)
    state["active_attempt"]["output_dir"] = str(tmp_path / "outputs" / "moved")
    save_yaml_atomic(state_path, state)
    with pytest.raises(ValueError, match="output_dir"):
        ResearchController.from_paths(state_path, ledger_path, adapter_path).run_until_blocked(wait=False)


def test_relative_attempt_paths_resolve_from_state_directory(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    workflow = [{"id": "produce", "kind": "command", "command_key": "produce"}]
    adapter_path, state_path, ledger_path = create_project(tmp_path, workflow)
    state = load_yaml(state_path)
    state["active_attempt"]["output_dir"] = "outputs/attempt_001"
    state["active_attempt"]["contract_path"] = "contracts/attempt_001.yaml"
    save_yaml_atomic(state_path, state)
    other = tmp_path / "unrelated-cwd"
    other.mkdir()
    monkeypatch.chdir(other)
    controller = ResearchController.from_paths(state_path, ledger_path, adapter_path)
    controller.initialize()
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    assert ledger["attempt_output_dir"] == str((tmp_path / "outputs" / "attempt_001").resolve())


def test_new_attempt_cannot_reuse_previous_output_directory(tmp_path: Path) -> None:
    workflow = [{"id": "produce", "kind": "command", "command_key": "produce"}]
    adapter_path, state_path, ledger_path = create_project(tmp_path, workflow)
    controller = ResearchController.from_paths(state_path, ledger_path, adapter_path)
    controller.initialize()
    state = load_yaml(state_path)
    state["active_attempt"]["attempt_id"] = "attempt_002"
    save_yaml_atomic(state_path, state)
    with pytest.raises(ValueError, match="reuses.*output"):
        ResearchController.from_paths(state_path, ledger_path, adapter_path).initialize()
