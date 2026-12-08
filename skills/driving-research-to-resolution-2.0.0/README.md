# Driving Research to Resolution V2

V2 turns the original evidence-governance skill into a recoverable research execution harness.

## What changed from V1

V1 could classify evidence but stopped after recommending the next experiment. V2 adds:

- a deterministic controller;
- a durable execution ledger;
- long-running command launch and monitoring;
- internal agent-task handoffs;
- artifact contracts and declarative gates;
- automatic resume after each transition;
- bounded repair and circuit breaking;
- project adapters for repository-specific commands.

## Quick synthetic verification

```bash
cd examples/synthetic
../../scripts/run-until-blocked "$PWD"
```

Expected final status: `TERMINAL` with `SUCCESS`.

## Installation

Copy this directory into `~/.agents/skills/driving-research-to-resolution/` or the runtime-specific personal skills directory. PyYAML is required.

## Important limitation

The Python controller can fully execute declared command, validation, and gate steps. Agent steps require a runtime capable of code/tool execution. `SKILL.md` instructs that runtime to dispatch the required sub-skill and immediately resume; the skill itself is not a background daemon outside an active agent runtime.
