#!/usr/bin/env python3
import argparse
import json
import pathlib
import sys


def resolve_target(workdir: pathlib.Path, raw_path: str) -> pathlib.Path:
    target = pathlib.Path(raw_path)
    if not target.is_absolute():
        target = (workdir / target).resolve()
        try:
            target.relative_to(workdir.resolve())
        except ValueError as exc:
            raise ValueError(f"artifact path escapes workdir: {raw_path}") from exc
    return target


def write_content(target: pathlib.Path, content, fmt: str) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    if fmt == "json":
        if isinstance(content, str):
            try:
                parsed = json.loads(content)
            except json.JSONDecodeError:
                target.write_text(content, encoding="utf-8")
            else:
                target.write_text(json.dumps(parsed, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        else:
            target.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        return

    if isinstance(content, (dict, list)):
        target.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        target.write_text(str(content), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Materialize audit artifacts declared in worker JSON output.")
    parser.add_argument("result_json", help="Path to the worker result JSON file")
    parser.add_argument("--workdir", required=True, help="Base directory for relative artifact paths")
    args = parser.parse_args()

    result_path = pathlib.Path(args.result_json)
    workdir = pathlib.Path(args.workdir).resolve()
    data = json.loads(result_path.read_text(encoding="utf-8"))

    items = data.get("audit_artifacts") or data.get("artifacts_to_write") or []
    if not isinstance(items, list):
        raise ValueError("audit_artifacts must be a list when present")

    for item in items:
        if not isinstance(item, dict):
            raise ValueError("each audit_artifacts entry must be an object")
        raw_path = item.get("path")
        if not raw_path:
            raise ValueError("audit_artifacts entry missing path")
        content = item.get("content", "")
        fmt = item.get("format", "text")
        target = resolve_target(workdir, raw_path)
        write_content(target, content, fmt)
        print(f"WROTE {target}")

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"materialize-worker-artifacts.py: {exc}", file=sys.stderr)
        raise SystemExit(1)
