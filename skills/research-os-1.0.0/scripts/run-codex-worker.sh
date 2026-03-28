#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage:
  run-codex-worker.sh \
    --prompt-file FILE \
    --schema-file FILE \
    --output-file FILE \
    --workdir DIR \
    [--sandbox read-only|workspace-write|danger-full-access] \
    [--model MODEL] \
    [--profile PROFILE] \
    [--add-dir DIR ...] \
    [--json-events-file FILE] \
    [--skip-git-repo-check] \
    [--ephemeral] \
    [--dry-run]

Description:
  Shared runner for OpenClaw / Research OS skills that delegate bounded work
  to Codex CLI via `codex exec`.

Required:
  --prompt-file FILE       Prompt text to send to Codex via stdin
  --schema-file FILE       JSON Schema for the final Codex response
  --output-file FILE       Path where Codex writes the final message
  --workdir DIR            Working directory passed to `codex exec --cd`

Optional:
  --sandbox MODE           Default: workspace-write
  --model MODEL            Codex model override
  --profile PROFILE        Codex profile override
  --add-dir DIR            Additional writable directory (repeatable)
  --json-events-file FILE  Capture JSONL progress/event stream
  --skip-git-repo-check    Allow execution outside git repo
  --ephemeral              Do not persist Codex session state
  --dry-run                Print the final command and exit
  --help                   Show this help
EOF
}

die() {
  echo "run-codex-worker.sh: $*" >&2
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
sandbox="workspace-write"
model=""
profile=""
json_events_file=""
skip_git_repo_check=0
ephemeral=0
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
    --sandbox)
      need_value "$1" "${2-}"
      sandbox="$2"
      shift 2
      ;;
    --model)
      need_value "$1" "${2-}"
      model="$2"
      shift 2
      ;;
    --profile)
      need_value "$1" "${2-}"
      profile="$2"
      shift 2
      ;;
    --add-dir)
      need_value "$1" "${2-}"
      add_dirs+=("$2")
      shift 2
      ;;
    --json-events-file)
      need_value "$1" "${2-}"
      json_events_file="$2"
      shift 2
      ;;
    --skip-git-repo-check)
      skip_git_repo_check=1
      shift
      ;;
    --ephemeral)
      ephemeral=1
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

command -v codex >/dev/null 2>&1 || die "codex CLI not found in PATH"
[[ -n "$prompt_file" ]] || die "--prompt-file is required"
[[ -n "$schema_file" ]] || die "--schema-file is required"
[[ -n "$output_file" ]] || die "--output-file is required"
[[ -n "$workdir" ]] || die "--workdir is required"
[[ -f "$prompt_file" ]] || die "prompt file not found: $prompt_file"
[[ -f "$schema_file" ]] || die "schema file not found: $schema_file"
[[ -d "$workdir" ]] || die "workdir not found: $workdir"

mkdir -p "$(dirname "$output_file")"
if [[ -n "$json_events_file" ]]; then
  mkdir -p "$(dirname "$json_events_file")"
fi

cmd=(
  codex exec
  --cd "$workdir"
  --sandbox "$sandbox"
  --output-schema "$schema_file"
  --output-last-message "$output_file"
  --color never
)

if [[ -n "$model" ]]; then
  cmd+=(-m "$model")
fi

if [[ -n "$profile" ]]; then
  cmd+=(-p "$profile")
fi

for dir in "${add_dirs[@]}"; do
  cmd+=(--add-dir "$dir")
done

if (( skip_git_repo_check )); then
  cmd+=(--skip-git-repo-check)
fi

if (( ephemeral )); then
  cmd+=(--ephemeral)
fi

if [[ -n "$json_events_file" ]]; then
  cmd+=(--json)
fi

cmd+=(-)

if (( dry_run )); then
  printf '%q ' "${cmd[@]}"
  printf '< %q\n' "$prompt_file"
  exit 0
fi

if [[ -n "$json_events_file" ]]; then
  set -o pipefail
  "${cmd[@]}" <"$prompt_file" | tee "$json_events_file"
else
  "${cmd[@]}" <"$prompt_file"
fi

python3 /home/wyuan/.openclaw/workspace/skills/research-os-1.0.0/scripts/materialize-worker-artifacts.py \
  --workdir "$workdir" \
  "$output_file"
