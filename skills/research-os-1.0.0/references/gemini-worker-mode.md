# Gemini Worker Mode

Shared worker mode for Gemini CLI tasks that are primarily reviewer-style, critic-style, or read-heavy analysis.

## Best Fit

Use Gemini worker mode for:
- reviewer simulation
- area-chair / meta-review style critique
- structured manuscript criticism
- read-heavy synthesis where local files are inputs and write scope is minimal

## Limitations

Gemini CLI does not expose native JSON Schema enforcement in the CLI. The shared runner therefore:
- captures raw text output
- requires the prompt to return JSON only
- parses JSON post hoc
- validates against schema when Python `jsonschema` is available

## Shared Runner

`../scripts/run-gemini-worker.sh`
`../scripts/render-worker-prompt.py`

## Required Skill Assets

Each Gemini-backed skill should provide:
- a prompt template
- a JSON schema
- optional audit artifact entries in the final JSON

Typical flow:

1. Render the prompt template with `../scripts/render-worker-prompt.py`
2. Run `../scripts/run-gemini-worker.sh`
3. Feed the result JSON plus audit files into the next actor step

## Audit Pattern

Prefer returning:
- structured review JSON
- markdown reviewer files
- markdown AC / meta-review file
- summary markdown

These should be declared under `audit_artifacts` so the shared materializer can write them to disk automatically.
