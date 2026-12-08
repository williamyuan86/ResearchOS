from __future__ import annotations

import json
import math
import operator
from pathlib import Path
from typing import Any, Callable

from .artifact_validator import resolve_path
from .contracts import GateResult


OPS: dict[str, Callable[[Any, Any], bool]] = {
    ">": operator.gt,
    ">=": operator.ge,
    "<": operator.lt,
    "<=": operator.le,
    "==": operator.eq,
    "!=": operator.ne,
}


class GateRunner:
    def evaluate(self, output_dir: Path, gate: dict[str, Any]) -> GateResult:
        if "all" in gate and "any" in gate:
            raise ValueError("Gate cannot contain both all and any")
        mode = "all" if "all" in gate else "any" if "any" in gate else None
        if mode is None:
            raise ValueError("Gate requires all or any conditions")
        raw_conditions = gate[mode]
        if not isinstance(raw_conditions, list) or not raw_conditions:
            raise ValueError("Gate condition list must be non-empty")
        results: list[dict[str, Any]] = []
        for condition in raw_conditions:
            file_path = Path(output_dir) / condition["file"]
            data = json.loads(file_path.read_text(encoding="utf-8"))
            actual = resolve_path(data, condition["path"])
            expected = condition["value"]
            op_name = condition["op"]
            if op_name not in OPS:
                raise ValueError(f"Unsupported gate operator: {op_name}")
            if isinstance(actual, float) and math.isnan(actual):
                passed = False
            else:
                passed = bool(OPS[op_name](actual, expected))
            results.append({**condition, "actual": actual, "passed": passed})
        passed = all(r["passed"] for r in results) if mode == "all" else any(
            r["passed"] for r in results
        )
        return GateResult(passed, mode, tuple(results))
