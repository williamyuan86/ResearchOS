from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping

TERMINAL_RESEARCH_STATES = {
    "SUCCESS",
    "CLAIM_NARROWED",
    "HYPOTHESIS_REJECTED",
    "PAUSED_RESOURCE_LIMIT",
}

VALID_STEP_KINDS = {"agent", "command", "artifact_validation", "gate"}


@dataclass(frozen=True)
class RenderedCommand:
    command_key: str
    command: str
    cwd: Path
    env: Mapping[str, str]
    timeout_seconds: float


@dataclass(frozen=True)
class ValidationReport:
    valid: bool
    errors: tuple[str, ...]
    checked_files: tuple[str, ...]


@dataclass(frozen=True)
class GateResult:
    passed: bool
    mode: str
    conditions: tuple[dict[str, Any], ...]
