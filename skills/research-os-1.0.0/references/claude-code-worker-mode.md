# Claude Code Worker Mode

Shared worker mode for Claude Code tasks that need bounded local implementation or file-aware drafting/refinement.

## Best Fit

Use Claude Code worker mode for:
- experiment code implementation
- config and runbook scaffolding
- manuscript drafting into files
- section-level or full-draft refinement with local file edits

## Shared Runner

`../scripts/run-claude-code-worker.sh`
`../scripts/render-worker-prompt.py`

## Required Skill Assets

Each Claude-backed skill should provide:
- a prompt template
- a JSON schema
- declared write scope
- `writes_performed` in the final JSON
- optional `audit_artifacts` for human audit trails

Typical flow:

1. Render the prompt template with `../scripts/render-worker-prompt.py`
2. Run `../scripts/run-claude-code-worker.sh`
3. Use the schema-validated JSON plus materialized audit files as the downstream handoff

## Division Of Labor

- Codex: planning, structuring, local synthesis
- Claude Code: implementation and file-aware writing/editing

This split is especially useful for:
- `experiment-planner` -> plan with Codex, implement with Claude Code
- `paper-writer` -> draft with Claude Code into manuscript files
- `paper-refiner` -> refine with Claude Code while preserving local structure
