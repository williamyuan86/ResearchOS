#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  run-gemini-worker.sh \
    --prompt-file FILE \
    --schema-file FILE \
    --output-file FILE \
    --workdir DIR \
    [--model MODEL] \
    [--approval-mode default|auto_edit|yolo|plan] \
    [--include-dir DIR ...] \
    [--raw-output-file FILE] \
    [--sandbox] \
    [--yolo] \
    [--dry-run]

Description:
  Shared Gemini CLI runner for read-heavy reviewer / critic style worker tasks.
  Gemini does not provide native JSON Schema enforcement in the CLI, so this
  runner post-validates JSON output and materializes any declared audit artifacts.
EOF
}

die() {
  echo "run-gemini-worker.sh: $*" >&2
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
approval_mode="plan"
raw_output_file=""
use_sandbox=0
use_yolo=0
dry_run=0
declare -a include_dirs=()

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
    --approval-mode)
      need_value "$1" "${2-}"
      approval_mode="$2"
      shift 2
      ;;
    --include-dir)
      need_value "$1" "${2-}"
      include_dirs+=("$2")
      shift 2
      ;;
    --raw-output-file)
      need_value "$1" "${2-}"
      raw_output_file="$2"
      shift 2
      ;;
    --sandbox)
      use_sandbox=1
      shift
      ;;
    --yolo)
      use_yolo=1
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

command -v gemini >/dev/null 2>&1 || die "gemini CLI not found in PATH"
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

cmd=(
  gemini
  --prompt ""
  --output-format text
  --approval-mode "$approval_mode"
)

if [[ -n "$model" ]]; then
  cmd+=(-m "$model")
fi

if (( use_sandbox )); then
  cmd+=(--sandbox)
fi

if (( use_yolo )); then
  cmd+=(--yolo)
fi

for dir in "${include_dirs[@]}"; do
  cmd+=(--include-directories "$dir")
done

if (( dry_run )); then
  (
    cd "$workdir"
    printf '%q ' "${cmd[@]}"
    printf '< %q\n' "$prompt_file"
  )
  exit 0
fi

(
  cd "$workdir"
  "${cmd[@]}" <"$prompt_file" >"$raw_output_file"
)

python3 - "$raw_output_file" "$schema_file" "$output_file" <<'PY'
import json
import pathlib
import sys

raw_path = pathlib.Path(sys.argv[1])
schema_path = pathlib.Path(sys.argv[2])
output_path = pathlib.Path(sys.argv[3])

raw_text = raw_path.read_text(encoding="utf-8").strip()
if not raw_text:
    raise SystemExit("empty Gemini output")

data = json.loads(raw_text)
schema = json.loads(schema_path.read_text(encoding="utf-8"))

try:
    import jsonschema  # type: ignore
except Exception:
    jsonschema = None

if jsonschema is not None:
    jsonschema.validate(data, schema)

output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
PY

python3 /home/wyuan/.openclaw/workspace/skills/research-os-1.0.0/scripts/materialize-worker-artifacts.py \
  --workdir "$workdir" \
  "$output_file"

if (( cleanup_raw )); then
  rm -f "$raw_output_file"
fi
