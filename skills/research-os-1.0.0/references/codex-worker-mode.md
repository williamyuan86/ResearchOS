# Codex Worker Mode

Shared worker mode for OpenClaw / Research OS skills that want to delegate a bounded local task to Codex CLI.

## When To Use

Use Codex worker mode when a skill needs:
- bounded local synthesis from existing artifacts
- repo or config inspection in a local workspace
- structured JSON output enforced by schema
- scaffolding or file generation inside an explicit write scope

Do not use it as a substitute for upstream retrieval, paper discovery, or high-level orchestration.

## Required Pieces

Every delegating skill should provide:
- a skill-specific prompt template
- a skill-specific JSON schema
- a `delegation_request` block in its structured output
- a `delegation_result` block after the worker finishes
- optional `audit_artifacts` when human-auditable files should be materialized

Shared runtime asset:
- `../scripts/run-codex-worker.sh`
- `../scripts/render-worker-prompt.py`

## Recommended Delegation Request Shape

```yaml
delegation_request:
  enabled: true
  target: "codex-cli"
  task_type: "<skill-specific task>"
  prompt_template: "references/codex-worker-prompt.md"
  output_schema: "references/codex-output-schema.json"
  output_path: "<artifact path>"
  workdir: "<absolute path>"
  writable_roots:
    - "<absolute path>"
  input_artifacts:
    - "<artifact path>"
  task_goal: "<why the worker is being invoked>"
```

## Runner Invocation

```bash
python3 ../scripts/render-worker-prompt.py \
  --template-file references/codex-worker-prompt.md \
  --context-json /abs/path/worker-context.json \
  --output-file /abs/path/prompt.txt

../scripts/run-codex-worker.sh \
  --prompt-file /abs/path/prompt.txt \
  --schema-file /abs/path/schema.json \
  --output-file /abs/path/result.json \
  --workdir /abs/path/workdir \
  --sandbox workspace-write \
  --json-events-file /abs/path/events.jsonl
```

## Write Scope Rules

- Default to read-oriented worker tasks.
- Only allow file creation or modification when the caller explicitly supplies write scope.
- Keep writes inside the declared workspace or writable roots.
- The worker should list generated or modified files in its final JSON.

## Output Rules

- Final answer must be JSON only.
- JSON must match the supplied schema.
- If the worker lacks evidence, it should return `partial` or `failed`, not guess.
- If the worker writes files, it must report them explicitly.
- If the worker returns `audit_artifacts`, the shared materializer writes them to disk automatically.

## Integration Pattern

1. Parent skill emits `delegation_request`.
2. Orchestrator materializes a prompt from the skill template, for example with `../scripts/render-worker-prompt.py`.
3. Shared runner invokes `codex exec`.
4. Worker writes a schema-validated JSON artifact.
5. Parent skill ingests that artifact and continues orchestration.
