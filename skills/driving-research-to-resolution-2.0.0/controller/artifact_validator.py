from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .contracts import ValidationReport


def resolve_path(data: Any, dotted_path: str) -> Any:
    current = data
    for token in dotted_path.split("."):
        if isinstance(current, dict) and token in current:
            current = current[token]
        elif isinstance(current, list) and token.isdigit() and int(token) < len(current):
            current = current[int(token)]
        else:
            raise KeyError(dotted_path)
    return current


class ArtifactValidator:
    def validate(self, output_dir: Path, contract: dict[str, Any]) -> ValidationReport:
        output_dir = Path(output_dir)
        errors: list[str] = []
        checked: list[str] = []
        for rel in contract.get("required_files", []):
            path = output_dir / rel
            checked.append(str(rel))
            if not path.is_file():
                errors.append(f"Missing required file: {rel}")
        for rel, json_contract in contract.get("json_files", {}).items():
            path = output_dir / rel
            checked.append(str(rel))
            if not path.is_file():
                errors.append(f"Missing JSON file: {rel}")
                continue
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"Invalid JSON file {rel}: {exc}")
                continue
            for dotted in json_contract.get("required_paths", []):
                try:
                    resolve_path(data, dotted)
                except KeyError:
                    errors.append(f"Missing JSON path {dotted} in {rel}")
        return ValidationReport(not errors, tuple(errors), tuple(dict.fromkeys(checked)))
