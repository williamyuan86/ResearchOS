from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .artifact_validator import ArtifactValidator
from .project_adapter import ProjectAdapter
from .research_controller import ResearchController
from .state_io import load_yaml


def paths_from_root(root: Path, args: argparse.Namespace) -> tuple[Path, Path, Path]:
    return (
        Path(args.state or root / "research-state.yaml"),
        Path(args.ledger or root / "execution-ledger.json"),
        Path(args.adapter or root / "project-adapter.yaml"),
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="drtr-v2")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--state", type=Path)
    parser.add_argument("--ledger", type=Path)
    parser.add_argument("--adapter", type=Path)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init")
    resume = sub.add_parser("resume")
    resume.add_argument("--wait", action="store_true")
    run = sub.add_parser("run-until-blocked")
    run.add_argument("--no-wait", action="store_true")
    complete = sub.add_parser("complete-action")
    complete.add_argument("--action-id", required=True)
    complete.add_argument("--status", choices=["DONE", "FAILED", "BLOCKED"], required=True)
    complete.add_argument("--result-json", default="{}")
    sub.add_parser("status")
    validate = sub.add_parser("validate-artifacts")
    validate.add_argument("--contract-key", required=True)
    validate.add_argument("--output-dir", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = args.root.resolve()
    state_path, ledger_path, adapter_path = paths_from_root(root, args)
    controller = ResearchController.from_paths(state_path, ledger_path, adapter_path)
    if args.command == "init":
        result: dict[str, Any] = {"status": "INITIALIZED", "ledger": controller.initialize()}
    elif args.command == "resume":
        result = controller.run_until_blocked(wait=args.wait)
    elif args.command == "run-until-blocked":
        result = controller.run_until_blocked(wait=not args.no_wait)
    elif args.command == "complete-action":
        payload = json.loads(args.result_json)
        action = controller.complete_agent_action(args.action_id, args.status, payload)
        result = {"status": "ACTION_COMPLETED", "action": action}
    elif args.command == "status":
        result = controller.status()
    elif args.command == "validate-artifacts":
        adapter = ProjectAdapter.load(adapter_path)
        state = load_yaml(state_path)
        output = args.output_dir or Path(state["active_attempt"]["output_dir"])
        report = ArtifactValidator().validate(output, adapter.result_contract(args.contract_key))
        result = {
            "status": "VALID" if report.valid else "INVALID",
            "errors": list(report.errors),
            "checked_files": list(report.checked_files),
        }
    else:
        raise AssertionError(args.command)
    print(json.dumps(result, indent=2, ensure_ascii=False, default=str))
    return 0 if result.get("status") not in {"BLOCKED", "INVALID"} else 2


if __name__ == "__main__":
    raise SystemExit(main())
