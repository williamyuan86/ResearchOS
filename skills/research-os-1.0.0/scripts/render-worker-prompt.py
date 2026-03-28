#!/usr/bin/env python3
import argparse
import json
import pathlib
import re
import sys


TOKEN_RE = re.compile(r"{{\s*([A-Za-z0-9_.-]+)\s*}}")


def load_context(context_path: str | None, pairs: list[str]) -> dict[str, object]:
    context: dict[str, object] = {}
    if context_path:
        path = pathlib.Path(context_path)
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("context JSON must be an object")
        context.update(data)

    for pair in pairs:
        if "=" not in pair:
            raise ValueError(f"invalid --set value: {pair!r}")
        key, value = pair.split("=", 1)
        if not key:
            raise ValueError(f"invalid empty key in --set value: {pair!r}")
        context[key] = value

    return context


def stringify(value: object) -> str:
    if isinstance(value, str):
        return value
    return json.dumps(value, ensure_ascii=False, indent=2)


def render(template: str, context: dict[str, object], allow_missing: bool) -> str:
    missing: set[str] = set()

    def replace(match: re.Match[str]) -> str:
        key = match.group(1)
        if key not in context:
            missing.add(key)
            return match.group(0)
        return stringify(context[key])

    rendered = TOKEN_RE.sub(replace, template)
    if missing and not allow_missing:
        missing_list = ", ".join(sorted(missing))
        raise ValueError(f"missing template values for: {missing_list}")
    return rendered


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a worker prompt template with JSON or key=value context.")
    parser.add_argument("--template-file", required=True, help="Path to the prompt template file")
    parser.add_argument("--output-file", required=True, help="Path to write the rendered prompt")
    parser.add_argument("--context-json", help="Path to a JSON object file supplying template values")
    parser.add_argument("--set", action="append", default=[], help="Template value override in key=value form")
    parser.add_argument("--allow-missing", action="store_true", help="Leave unresolved {{tokens}} in place")
    args = parser.parse_args()

    template_path = pathlib.Path(args.template_file)
    output_path = pathlib.Path(args.output_file)

    if not template_path.is_file():
        raise FileNotFoundError(f"template file not found: {template_path}")

    context = load_context(args.context_json, args.set)
    template = template_path.read_text(encoding="utf-8")
    rendered = render(template, context, args.allow_missing)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(rendered, encoding="utf-8")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"render-worker-prompt.py: {exc}", file=sys.stderr)
        raise SystemExit(1)
