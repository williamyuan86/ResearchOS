from __future__ import annotations

from pathlib import Path
from typing import Any

from .artifact_validator import ArtifactValidator
from .execution_ledger import ExecutionLedgerStore
from .gate_runner import GateRunner
from .process_manager import ProcessManager
from .project_adapter import ProjectAdapter
from .state_io import load_yaml, save_yaml_atomic
from .transition_engine import active_attempt, apply_gate_branch, is_terminal


class ResearchController:
    def __init__(
        self,
        state_path: Path,
        ledger_path: Path,
        adapter: ProjectAdapter,
    ):
        self.state_path = Path(state_path)
        self.ledger_store = ExecutionLedgerStore(Path(ledger_path))
        self.adapter = adapter
        self.process_manager = ProcessManager()
        self.artifact_validator = ArtifactValidator()
        self.gate_runner = GateRunner()

    @classmethod
    def from_paths(
        cls,
        state_path: Path,
        ledger_path: Path,
        adapter_path: Path,
    ) -> "ResearchController":
        return cls(Path(state_path), Path(ledger_path), ProjectAdapter.load(Path(adapter_path)))

    def initialize(self) -> dict[str, Any]:
        state = load_yaml(self.state_path)
        attempt = active_attempt(state)
        research_id = str(state.get("research_id", ""))
        if not research_id:
            raise ValueError("research-state.yaml requires research_id")
        attempt_id = str(attempt["attempt_id"])
        output_dir = str(self._resolve_state_path(attempt["output_dir"]))
        if not self.ledger_store.exists():
            ledger = self.ledger_store.initialize(
                research_id,
                attempt_id=attempt_id,
                attempt_output_dir=output_dir,
            )
            self.ledger_store.append_history(
                ledger, "controller_initialized", attempt_id=attempt_id, output_dir=output_dir
            )
            self.ledger_store.save(ledger)
            return ledger
        ledger = self.ledger_store.load()
        if ledger.get("research_id") != research_id:
            raise ValueError("execution ledger research_id does not match research state")
        prior_attempt = ledger.get("current_attempt_id")
        if prior_attempt == attempt_id:
            if ledger.get("attempt_output_dir") != output_dir:
                raise ValueError("active attempt output_dir changed after ledger initialization")
        else:
            if ledger.get("running_process") or ledger.get("pending_action"):
                raise ValueError("Cannot switch attempts with unresolved execution work")
            registry = ledger.setdefault("attempt_registry", {})
            for registered_attempt, registered_output in registry.items():
                if registered_attempt != attempt_id and registered_output == output_dir:
                    raise ValueError(
                        f"Attempt {attempt_id} reuses previous output directory from {registered_attempt}: {output_dir}"
                    )
            registry[attempt_id] = output_dir
            ledger["current_attempt_id"] = attempt_id
            ledger["attempt_output_dir"] = output_dir
            ledger["current_step_index"] = 0
            ledger["repair_rounds"] = {}
            ledger["controller_status"] = "IDLE"
            self.ledger_store.append_history(
                ledger, "attempt_switched", attempt_id=attempt_id, output_dir=output_dir
            )
            self.ledger_store.save(ledger)
        return ledger

    def complete_agent_action(
        self, action_id: str, status: str, result: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        ledger = self.ledger_store.load()
        action = self.ledger_store.complete_agent_action(ledger, action_id, status, result)
        if status == "DONE" and action.get("advance_on_completion"):
            ledger["current_step_index"] = int(ledger.get("current_step_index", 0)) + 1
        elif status in {"FAILED", "BLOCKED"}:
            ledger["controller_status"] = "BLOCKED"
        self.ledger_store.save(ledger)
        return action

    def run_until_blocked(self, *, wait: bool = False) -> dict[str, Any]:
        self.initialize()
        for _ in range(10000):
            state = load_yaml(self.state_path)
            attempt = active_attempt(state)
            ledger = self.ledger_store.load()
            self._assert_attempt_identity(attempt, ledger)

            if is_terminal(state):
                ledger["controller_status"] = "TERMINAL"
                self.ledger_store.append_history(
                    ledger, "research_terminal", terminal_status=state["terminal_status"]
                )
                self.ledger_store.save(ledger)
                return {"status": "TERMINAL", "terminal_status": state["terminal_status"]}

            if ledger.get("controller_status") == "BLOCKED":
                return {"status": "BLOCKED", "reason": ledger.get("blocked_reason", "Blocked")}

            pending = ledger.get("pending_action")
            if pending is not None:
                return {"status": "ACTION_REQUIRED", "action": pending}

            running = ledger.get("running_process")
            if running is not None:
                result = (
                    self.process_manager.wait(running, self.adapter.poll_seconds)
                    if wait
                    else self.process_manager.status(running)
                )
                if result["state"] == "RUNNING":
                    ledger["controller_status"] = "RUNNING_COMMAND"
                    self.ledger_store.save(ledger)
                    return {"status": "RUNNING", "process": running}
                ledger["running_process"] = None
                if result["state"] == "FINISHED" and result.get("exit_code") == 0:
                    self.ledger_store.append_history(
                        ledger,
                        "command_completed",
                        step_id=running["step_id"],
                        exit_code=0,
                        log_path=running["log_path"],
                    )
                    ledger["current_step_index"] += 1
                    ledger["controller_status"] = "IDLE"
                    self.ledger_store.save(ledger)
                    continue
                reason = result.get("reason") or f"Command exited {result.get('exit_code')}"
                response = self._engineering_failure(
                    state, attempt, ledger, running["step_id"], reason, running.get("log_path")
                )
                self.ledger_store.save(ledger)
                return response

            workflow = attempt["workflow"]
            index = int(ledger.get("current_step_index", 0))
            if index >= len(workflow):
                action = self.ledger_store.create_agent_action(
                    ledger,
                    attempt_id=attempt["attempt_id"],
                    step_id="scientific-adjudication",
                    role="scientific-adjudicator",
                    required_skill="driving-research-to-resolution",
                    brief=(
                        "The active workflow is complete but research is non-terminal. Read the frozen "
                        "contract, evidence, and gate outputs. Update research-state.yaml with either a "
                        "terminal_status or one new active_attempt with exactly one discriminating workflow. "
                        "Do not ask the user whether to continue."
                    ),
                    advance_on_completion=False,
                )
                self.ledger_store.save(ledger)
                return {"status": "ACTION_REQUIRED", "action": action}

            step = workflow[index]
            kind = step["kind"]
            if kind == "agent":
                action = self.ledger_store.create_agent_action(
                    ledger,
                    attempt_id=attempt["attempt_id"],
                    step_id=step["id"],
                    role=step.get("role", "implementer"),
                    required_skill=step.get(
                        "required_skill", "superpowers:subagent-driven-development"
                    ),
                    brief=step.get("brief", "Execute the frozen workflow step."),
                    advance_on_completion=True,
                    metadata={"expected_artifacts": step.get("expected_artifacts", [])},
                )
                self.ledger_store.save(ledger)
                return {"status": "ACTION_REQUIRED", "action": action}

            if kind == "command":
                context = self._context(state, attempt, step)
                rendered = self.adapter.render_command(step["command_key"], context)
                run_dir = (
                    self._resolve_state_path(attempt["output_dir"])
                    / ".drtr"
                    / "runs"
                    / step["id"]
                    / f"round_{self._repair_count(ledger, step['id']) + 1:02d}"
                )
                metadata = self.process_manager.launch(rendered, run_dir=run_dir)
                metadata.update(
                    {
                        "attempt_id": attempt["attempt_id"],
                        "step_id": step["id"],
                        "output_dir": str(self._resolve_state_path(attempt["output_dir"])),
                    }
                )
                ledger["running_process"] = metadata
                ledger["controller_status"] = "RUNNING_COMMAND"
                self.ledger_store.append_history(
                    ledger,
                    "command_launched",
                    step_id=step["id"],
                    command_key=step["command_key"],
                    pid=metadata["pid"],
                    log_path=metadata["log_path"],
                )
                self.ledger_store.save(ledger)
                if wait:
                    continue
                return {"status": "RUNNING", "process": metadata}

            if kind == "artifact_validation":
                report = self.artifact_validator.validate(
                    self._resolve_state_path(attempt["output_dir"]),
                    self.adapter.result_contract(step["contract_key"]),
                )
                if not report.valid:
                    response = self._engineering_failure(
                        state,
                        attempt,
                        ledger,
                        step["id"],
                        "; ".join(report.errors),
                        None,
                    )
                    self.ledger_store.save(ledger)
                    return response
                self.ledger_store.append_history(
                    ledger,
                    "artifacts_validated",
                    step_id=step["id"],
                    checked_files=list(report.checked_files),
                )
                ledger["current_step_index"] += 1
                self.ledger_store.save(ledger)
                continue

            if kind == "gate":
                result = self.gate_runner.evaluate(
                    self._resolve_state_path(attempt["output_dir"]), self.adapter.gate(step["gate_key"])
                )
                evidence = {
                    "attempt_id": attempt["attempt_id"],
                    "step_id": step["id"],
                    "gate_key": step["gate_key"],
                    "verdict": "PASS" if result.passed else "FAIL",
                    "conditions": list(result.conditions),
                }
                state.setdefault("evidence", []).append(evidence)
                apply_gate_branch(state, step.get("on_pass") if result.passed else step.get("on_fail"))
                save_yaml_atomic(self.state_path, state)
                ledger["current_step_index"] += 1
                self.ledger_store.append_history(
                    ledger,
                    "gate_evaluated",
                    step_id=step["id"],
                    gate_key=step["gate_key"],
                    verdict=evidence["verdict"],
                )
                self.ledger_store.save(ledger)
                continue

            raise AssertionError(f"Unreachable workflow kind: {kind}")
        raise RuntimeError("Controller transition limit exceeded")

    def status(self) -> dict[str, Any]:
        self.initialize()
        state = load_yaml(self.state_path)
        ledger = self.ledger_store.load()
        return {
            "research_id": state["research_id"],
            "stage": state.get("stage"),
            "terminal_status": state.get("terminal_status"),
            "controller_status": ledger.get("controller_status"),
            "current_attempt_id": ledger.get("current_attempt_id"),
            "current_step_index": ledger.get("current_step_index"),
            "running_process": ledger.get("running_process"),
            "pending_action": ledger.get("pending_action"),
        }

    def _engineering_failure(
        self,
        state: dict[str, Any],
        attempt: dict[str, Any],
        ledger: dict[str, Any],
        step_id: str,
        reason: str,
        log_path: str | None,
    ) -> dict[str, Any]:
        key = f"{attempt['attempt_id']}:{step_id}"
        count = int(ledger.setdefault("repair_rounds", {}).get(key, 0)) + 1
        ledger["repair_rounds"][key] = count
        self.ledger_store.append_history(
            ledger, "engineering_failure", step_id=step_id, repair_round=count, reason=reason
        )
        if count > self.adapter.max_repair_rounds:
            ledger["controller_status"] = "BLOCKED"
            ledger["blocked_reason"] = (
                f"Repair circuit breaker tripped for {step_id} after "
                f"{self.adapter.max_repair_rounds} repair rounds: {reason}"
            )
            return {"status": "BLOCKED", "reason": ledger["blocked_reason"]}
        brief = (
            f"A verified engineering failure occurred in attempt {attempt['attempt_id']} step {step_id}. "
            f"Root-cause evidence: {reason}. Log: {log_path or 'not available'}. "
            "Use systematic debugging, create a failing reproduction, implement one root-cause fix, "
            "run verification, record changed files and evidence, then mark this action DONE. "
            "Do not change the frozen scientific gate or advance the workflow."
        )
        action = self.ledger_store.create_agent_action(
            ledger,
            attempt_id=attempt["attempt_id"],
            step_id=f"repair:{step_id}:round:{count}",
            role="debugger",
            required_skill="superpowers:systematic-debugging",
            brief=brief,
            advance_on_completion=False,
            metadata={"failed_step_id": step_id, "repair_round": count, "log_path": log_path},
        )
        return {"status": "ACTION_REQUIRED", "action": action}


    def _resolve_state_path(self, raw: str | Path) -> Path:
        path = Path(raw)
        if not path.is_absolute():
            path = self.state_path.parent / path
        return path.resolve()

    @staticmethod
    def _repair_count(ledger: dict[str, Any], step_id: str) -> int:
        attempt_id = ledger.get("current_attempt_id")
        return int(ledger.get("repair_rounds", {}).get(f"{attempt_id}:{step_id}", 0))

    def _assert_attempt_identity(self, attempt: dict[str, Any], ledger: dict[str, Any]) -> None:
        if ledger.get("current_attempt_id") != attempt["attempt_id"]:
            raise ValueError("Ledger attempt differs from active attempt; reinitialize controller")
        resolved = str(self._resolve_state_path(attempt["output_dir"]))
        if ledger.get("attempt_output_dir") != resolved:
            raise ValueError("active attempt output_dir changed after ledger initialization")

    def _context(
        self, state: dict[str, Any], attempt: dict[str, Any], step: dict[str, Any]
    ) -> dict[str, Any]:
        return {
            "project_root": self.adapter.project_root,
            "research_id": state["research_id"],
            "attempt_id": attempt["attempt_id"],
            "output_dir": self._resolve_state_path(attempt["output_dir"]),
            "contract_path": self._resolve_state_path(attempt.get("contract_path", "")),
            "step_id": step["id"],
            "state_path": self.state_path.resolve(),
            "ledger_path": self.ledger_store.path.resolve(),
        }
