---
name: driving-research-to-resolution
version: 2.0.0
description: Use when an empirical research program must continue across implementation, long-running experiments, negative results, protocol repairs, context compaction, and repeated decisions until success, claim narrowing, rejection, or a genuine resource blocker.
---

# Driving Research to Resolution V2

## Overview

Run a falsifiable research line as a recoverable execution loop, not as a sequence of recommendations. V2 combines scientific governance with a deterministic controller and project-specific command adapter.

**Core principle:** after every completed transition, re-enter the controller. A state machine without an executor is only documentation.

**REQUIRED BACKGROUND:** Use `superpowers:systematic-debugging` for verified engineering failures and `superpowers:test-driven-development` for fixes or new implementation.

## CONTINUOUS EXECUTION

After activation, continue executing transitions without asking the user whether to proceed.

Do not stop after:

- proposing an experiment;
- writing or reviewing code;
- completing a smoke test;
- launching or finishing one formal run;
- parsing one result;
- evaluating one gate;
- updating the research state.

Stop only when:

1. `terminal_status` is `SUCCESS`, `CLAIM_NARROWED`, `HYPOTHESIS_REJECTED`, or `PAUSED_RESOURCE_LIMIT`;
2. credentials, data, hardware, permissions, or an unavailable runtime capability block progress;
3. an irreversible decision genuinely requires the user;
4. the configured repair circuit breaker trips.

`ACTION_REQUIRED` is an internal handoff, not a user checkpoint. Dispatch the required sub-skill, record completion, and immediately invoke `run-until-blocked` again.

## Required Project Files

At the research repository root maintain:

- `research-state.yaml` — scientific state and one active immutable attempt;
- `execution-ledger.json` — generated execution state, process metadata, repair rounds, and agent actions;
- `project-adapter.yaml` — repository commands, artifacts, gates, environment, and timeouts;
- immutable attempt contracts and output directories.

Start from `templates/`. Repository-specific commands never belong in this `SKILL.md`.

## Start or Resume

```bash
<skill-root>/scripts/init-research <project-root>
<skill-root>/scripts/run-until-blocked <project-root>
```

Read the returned JSON.

### `RUNNING`

Run the controller again with waiting enabled. The wrapper already waits by default. For external schedulers, use `resume-research` repeatedly.

### `ACTION_REQUIRED`

Read `action.required_skill`, `action.role`, and `action.brief`.

- Implementation or review: **REQUIRED SUB-SKILL:** use `superpowers:subagent-driven-development` when subagents exist; otherwise use `superpowers:executing-plans`.
- Engineering failure: **REQUIRED SUB-SKILL:** use `superpowers:systematic-debugging`, then TDD and verification.
- Scientific adjudication: apply `references/scientific-governance.md`; update `research-state.yaml` with either a terminal state or exactly one new discriminating attempt.

Record the action result:

```bash
<skill-root>/scripts/complete-agent-action \
  <project-root> <action-id> DONE '<json-result>'
```

Then immediately run `run-until-blocked` again.

### `BLOCKED`

Report the concrete blocker, preserved state, failed step, repair evidence, and restart condition. Do not convert it into a scientific negative result.

### `TERMINAL`

Verify artifacts, frozen gates, provenance, and claim scope before reporting the terminal verdict.

## Controller Workflow

Each active attempt contains ordered steps of four types:

| Kind | Controller behavior |
|---|---|
| `agent` | Emits an internal action for implementation, review, debugging, or adjudication |
| `command` | Renders and launches a declared command with PID, logs, timeout, and exit sentinel |
| `artifact_validation` | Checks required files and JSON paths before interpretation |
| `gate` | Evaluates frozen conditions and follows the declared PASS/FAIL branch |

The controller persists every transition. After context compaction, trust `execution-ledger.json`, process sentinels, output artifacts, and version control—not conversational memory.

## Engineering Repair Loop

A failed command or incomplete artifact creates a debugging action and leaves the workflow step unchanged. After a verified repair, the same frozen step reruns. The controller blocks after the configured number of repair rounds.

Never repair a scientific `FAIL`. Never change a frozen gate to make a run pass.

## Scientific Loop

When a workflow ends without a terminal verdict, the controller emits `scientific-adjudicator`. The adjudicator must choose one of:

- terminal verdict;
- claim narrowing with preserved broad failure;
- one new active attempt that distinguishes named explanations;
- resource pause with restart condition.

“Run more and see” is invalid.

## Project Adapter Contract

`project-adapter.yaml` declares:

- project root and environment;
- named commands with `{output_dir}`, `{attempt_id}`, `{contract_path}`, and related placeholders;
- required output files and JSON fields;
- immutable declarative gates;
- timeout, polling, and repair limits.

Use `examples/synthetic/project-adapter.yaml` as a starting point. Replace the example commands, paths, artifacts and gates with those declared for the project.

## Non-Negotiable Invariants

- One active attempt; unique output directory.
- No duplicate process launch while a prior process is unresolved.
- No source, metric, threshold, or exclusion changes after outcomes are read.
- Engineering smoke is not scientific evidence.
- Missing or NaN metrics remain invalid; never coerce them to zero.
- Oracle failure blocks weaker variants of the same mechanism.
- Previous attempts and verdicts are append-only.
