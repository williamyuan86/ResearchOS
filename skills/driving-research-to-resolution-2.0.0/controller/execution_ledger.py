from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from uuid import uuid4

from .state_io import load_json, save_json_atomic


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


class ExecutionLedgerStore:
    def __init__(self, path: Path):
        self.path = Path(path)

    def exists(self) -> bool:
        return self.path.exists()

    def initialize(
        self,
        research_id: str,
        *,
        attempt_id: str | None = None,
        attempt_output_dir: str | None = None,
    ) -> dict[str, Any]:
        now = utc_now()
        return {
            "schema_version": "drtr-execution-ledger-v2",
            "research_id": research_id,
            "controller_status": "IDLE",
            "current_attempt_id": attempt_id,
            "attempt_output_dir": attempt_output_dir,
            "current_step_index": 0,
            "attempt_registry": ({attempt_id: attempt_output_dir} if attempt_id and attempt_output_dir else {}),
            "running_process": None,
            "pending_action": None,
            "agent_actions": [],
            "repair_rounds": {},
            "history": [],
            "created_at": now,
            "updated_at": now,
        }

    def load(self) -> dict[str, Any]:
        if not self.exists():
            raise FileNotFoundError(self.path)
        return load_json(self.path)

    def save(self, ledger: dict[str, Any]) -> None:
        ledger["updated_at"] = utc_now()
        save_json_atomic(self.path, ledger)

    @staticmethod
    def append_history(ledger: dict[str, Any], event: str, **payload: Any) -> None:
        ledger.setdefault("history", []).append({"at": utc_now(), "event": event, **payload})

    def create_agent_action(
        self,
        ledger: dict[str, Any],
        *,
        attempt_id: str,
        step_id: str,
        role: str,
        required_skill: str,
        brief: str,
        advance_on_completion: bool = True,
        metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        if ledger.get("pending_action") is not None:
            return ledger["pending_action"]
        action = {
            "action_id": f"action_{uuid4().hex}",
            "attempt_id": attempt_id,
            "step_id": step_id,
            "role": role,
            "required_skill": required_skill,
            "brief": brief,
            "status": "PENDING",
            "created_at": utc_now(),
            "completed_at": None,
            "advance_on_completion": bool(advance_on_completion),
            "metadata": metadata or {},
            "result": None,
        }
        ledger["pending_action"] = action
        ledger.setdefault("agent_actions", []).append(action)
        ledger["controller_status"] = "ACTION_REQUIRED"
        self.append_history(
            ledger,
            "agent_action_created",
            action_id=action["action_id"],
            attempt_id=attempt_id,
            step_id=step_id,
            role=role,
        )
        return action

    def complete_agent_action(
        self,
        ledger: dict[str, Any],
        action_id: str,
        status: str,
        result: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        action = ledger.get("pending_action")
        if action is None or action.get("action_id") != action_id:
            raise ValueError(f"No pending action with id {action_id}")
        if status not in {"DONE", "FAILED", "BLOCKED"}:
            raise ValueError("Agent action status must be DONE, FAILED, or BLOCKED")
        action["status"] = status
        action["result"] = result or {}
        action["completed_at"] = utc_now()
        for recorded in ledger.get("agent_actions", []):
            if recorded.get("action_id") == action_id:
                recorded.update(action)
                break
        ledger["pending_action"] = None
        ledger["controller_status"] = "IDLE" if status == "DONE" else status
        self.append_history(ledger, "agent_action_completed", action_id=action_id, status=status)
        return action
