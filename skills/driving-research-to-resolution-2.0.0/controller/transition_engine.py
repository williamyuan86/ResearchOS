from __future__ import annotations

from typing import Any

from .contracts import TERMINAL_RESEARCH_STATES, VALID_STEP_KINDS


def is_terminal(state: dict[str, Any]) -> bool:
    return state.get("terminal_status") in TERMINAL_RESEARCH_STATES


def active_attempt(state: dict[str, Any]) -> dict[str, Any]:
    attempt = state.get("active_attempt")
    if not isinstance(attempt, dict):
        raise ValueError("research-state.yaml requires active_attempt")
    for key in ("attempt_id", "output_dir", "workflow"):
        if key not in attempt:
            raise ValueError(f"active_attempt missing {key}")
    if not isinstance(attempt["workflow"], list):
        raise ValueError("active_attempt.workflow must be a list")
    ids: set[str] = set()
    for step in attempt["workflow"]:
        if not isinstance(step, dict) or "id" not in step or "kind" not in step:
            raise ValueError("Every workflow step requires id and kind")
        if step["kind"] not in VALID_STEP_KINDS:
            raise ValueError(f"Unsupported workflow step kind: {step['kind']}")
        if step["id"] in ids:
            raise ValueError(f"Duplicate workflow step id: {step['id']}")
        ids.add(step["id"])
    return attempt


def apply_gate_branch(state: dict[str, Any], branch: dict[str, Any] | None) -> None:
    if not branch:
        return
    allowed = {"terminal_status", "stage", "next_experiment"}
    unknown = set(branch) - allowed
    if unknown:
        raise ValueError(f"Unsupported gate branch fields: {sorted(unknown)}")
    for key, value in branch.items():
        state[key] = value
