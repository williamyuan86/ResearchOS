from __future__ import annotations

from pathlib import Path
import re
from typing import Any

from .contracts import RenderedCommand
from .state_io import load_yaml


_PLACEHOLDER = re.compile(r"\{([A-Za-z_][A-Za-z0-9_]*)\}")


def _render_template(text: str, variables: dict[str, str]) -> str:
    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in variables:
            raise KeyError(f"Missing command template variable: {key}")
        return variables[key]
    return _PLACEHOLDER.sub(replace, text)


class ProjectAdapter:
    def __init__(self, path: Path, data: dict[str, Any]):
        self.path = Path(path).resolve()
        self.data = data
        if data.get("schema_version") != "drtr-project-adapter-v2":
            raise ValueError("Unsupported project adapter schema_version")
        root_raw = data.get("project", {}).get("root", ".")
        root = Path(root_raw)
        if not root.is_absolute():
            root = self.path.parent / root
        self.project_root = root.resolve()

    @classmethod
    def load(cls, path: Path) -> "ProjectAdapter":
        return cls(Path(path), load_yaml(Path(path)))

    @property
    def max_repair_rounds(self) -> int:
        return int(self.data.get("controller", {}).get("max_repair_rounds", 3))

    @property
    def poll_seconds(self) -> float:
        return float(self.data.get("controller", {}).get("poll_seconds", 5.0))

    def command_config(self, key: str) -> dict[str, Any]:
        try:
            config = self.data["commands"][key]
        except KeyError as exc:
            raise KeyError(f"Unknown command_key: {key}") from exc
        if isinstance(config, str):
            return {"command": config}
        if not isinstance(config, dict) or "command" not in config:
            raise ValueError(f"Command {key} must be a string or mapping with command")
        return config

    def render_command(self, key: str, context: dict[str, Any]) -> RenderedCommand:
        config = self.command_config(key)
        variables = {k: str(v) for k, v in context.items()}
        command = _render_template(str(config["command"]), variables)
        cwd_raw = _render_template(str(config.get("cwd", self.project_root)), variables)
        cwd = Path(cwd_raw)
        if not cwd.is_absolute():
            cwd = self.project_root / cwd
        env = {
            str(k): _render_template(str(v), variables)
            for k, v in self.data.get("runtime", {}).get("env", {}).items()
        }
        env.update(
            {
                str(k): _render_template(str(v), variables)
                for k, v in config.get("env", {}).items()
            }
        )
        timeout = float(
            config.get(
                "timeout_seconds",
                self.data.get("runtime", {}).get("default_timeout_seconds", 14400),
            )
        )
        return RenderedCommand(key, command, cwd.resolve(), env, timeout)

    def result_contract(self, key: str) -> dict[str, Any]:
        try:
            return self.data["result_contracts"][key]
        except KeyError as exc:
            raise KeyError(f"Unknown result contract: {key}") from exc

    def gate(self, key: str) -> dict[str, Any]:
        try:
            return self.data["gates"][key]
        except KeyError as exc:
            raise KeyError(f"Unknown gate: {key}") from exc
