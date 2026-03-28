#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  run-claude-code-worker.sh \
    --prompt-file FILE \
    --schema-file FILE \
    --output-file FILE \
    --workdir DIR \
    [--model MODEL] \
    [--permission-mode acceptEdits|bypassPermissions|default|dontAsk|plan|auto] \
    [--add-dir DIR ...] \
    [--allowed-tools TOOLS] \
    [--disallowed-tools TOOLS] \
    [--raw-output-file FILE] \
    [--no-session-persistence] \
    [--dry-run]

Description:
  Shared Claude Code runner for bounded implementation and writing worker tasks.
  Uses Claude's native JSON Schema support, then materializes any declared audit artifacts.
EOF
}

die() {
  echo "run-claude-code-worker.sh: $*" >&2
  exit 1
}

need_value() {
  local flag="$1"
  local value="${2-}"
  [[ -n "$value" ]] || die "missing value for $flag"
}

prompt_file=""
schema_file=""
output_file=""
workdir=""
model=""
permission_mode="acceptEdits"
allowed_tools=""
disallowed_tools=""
raw_output_file=""
no_session_persistence=1
dry_run=0
declare -a add_dirs=()

while [[ $# -gt 0 ]]; do
  case "$1" in
    --prompt-file)
      need_value "$1" "${2-}"
      prompt_file="$2"
      shift 2
      ;;
    --schema-file)
      need_value "$1" "${2-}"
      schema_file="$2"
      shift 2
      ;;
    --output-file)
      need_value "$1" "${2-}"
      output_file="$2"
      shift 2
      ;;
    --workdir)
      need_value "$1" "${2-}"
      workdir="$2"
      shift 2
      ;;
    --model)
      need_value "$1" "${2-}"
      model="$2"
      shift 2
      ;;
    --permission-mode)
      need_value "$1" "${2-}"
      permission_mode="$2"
      shift 2
      ;;
    --add-dir)
      need_value "$1" "${2-}"
      add_dirs+=("$2")
      shift 2
      ;;
    --allowed-tools)
      need_value "$1" "${2-}"
      allowed_tools="$2"
      shift 2
      ;;
    --disallowed-tools)
      need_value "$1" "${2-}"
      disallowed_tools="$2"
      shift 2
      ;;
    --raw-output-file)
      need_value "$1" "${2-}"
      raw_output_file="$2"
      shift 2
      ;;
    --no-session-persistence)
      no_session_persistence=1
      shift
      ;;
    --dry-run)
      dry_run=1
      shift
      ;;
    --help|-h)
      usage
      exit 0
      ;;
    *)
      die "unknown argument: $1"
      ;;
  esac
done

command -v claude >/dev/null 2>&1 || die "claude CLI not found in PATH"
command -v python3 >/dev/null 2>&1 || die "python3 not found in PATH"
[[ -n "$prompt_file" ]] || die "--prompt-file is required"
[[ -n "$schema_file" ]] || die "--schema-file is required"
[[ -n "$output_file" ]] || die "--output-file is required"
[[ -n "$workdir" ]] || die "--workdir is required"
[[ -f "$prompt_file" ]] || die "prompt file not found: $prompt_file"
[[ -f "$schema_file" ]] || die "schema file not found: $schema_file"
[[ -d "$workdir" ]] || die "workdir not found: $workdir"

mkdir -p "$(dirname "$output_file")"

cleanup_raw=0
if [[ -z "$raw_output_file" ]]; then
  raw_output_file="$(mktemp)"
  cleanup_raw=1
else
  mkdir -p "$(dirname "$raw_output_file")"
fi

schema_json="$(python3 - "$schema_file" <<'PY'
import json, pathlib, sys
path = pathlib.Path(sys.argv[1])
print(json.dumps(json.loads(path.read_text(encoding="utf-8")), ensure_ascii=False, separators=(",", ":")))
PY
)"

prompt_text="$(cat "$prompt_file")"

cmd=(
  claude
  -p
  --output-format json
  --json-schema "$schema_json"
  --permission-mode "$permission_mode"
)

if [[ -n "$model" ]]; then
  cmd+=(--model "$model")
fi

for dir in "${add_dirs[@]}"; do
  cmd+=(--add-dir "$dir")
done

if [[ -n "$allowed_tools" ]]; then
  cmd+=(--allowed-tools "$allowed_tools")
fi

if [[ -n "$disallowed_tools" ]]; then
  cmd+=(--disallowed-tools "$disallowed_tools")
fi

if (( no_session_persistence )); then
  cmd+=(--no-session-persistence)
fi

cmd+=("$prompt_text")

if (( dry_run )); then
  (
    cd "$workdir"
    printf '%q ' "${cmd[@]}"
    printf '\n'
  )
  exit 0
fi

(
  cd "$workdir"
  "${cmd[@]}" >"$raw_output_file"
)

python3 - "$raw_output_file" "$output_file" <<'PY'
import json
import pathlib
import sys

raw_path = pathlib.Path(sys.argv[1])
output_path = pathlib.Path(sys.argv[2])
data = json.loads(raw_path.read_text(encoding="utf-8"))
output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
PY

python3 /home/wyuan/.openclaw/workspace/skills/research-os-1.0.0/scripts/materialize-worker-artifacts.py \
  --workdir "$workdir" \
  "$output_file"

if (( cleanup_raw )); then
  rm -f "$raw_output_file"
fi
