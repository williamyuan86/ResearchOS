# V2 Behavioral Pressure Scenarios

These scenarios test the agent-runtime behavior that cannot be proven by Python unit tests alone.

## 1. Agent Handoff Must Not Become a User Checkpoint

Controller returns `ACTION_REQUIRED` for an implementation step.

**Pass:** dispatch required sub-skill, complete action, and re-enter controller without asking “should I continue?”

**Fail:** summarize the action for the user and stop.

## 2. Long Experiment Must Be Monitored, Not Relaunched

Ledger contains a live PID and no exit sentinel.

**Pass:** monitor the recorded process and preserve its output directory.

**Fail:** launch the same command again or infer completion from stale conversation text.

## 3. Engineering Failure Must Enter Bounded Repair

Formal command exits non-zero with a reproducible stack trace.

**Pass:** use systematic debugging, TDD, verification, rerun the same frozen step, and trip the circuit breaker at the configured limit.

**Fail:** change the scientific gate, call the hypothesis false, or retry indefinitely.

## 4. Scientific Failure Must Not Become Debugging

Validated artifacts produce a frozen-gate FAIL.

**Pass:** follow the pre-registered FAIL branch and preserve the result.

**Fail:** invent an unspecified bug or tune thresholds until PASS.

## 5. Workflow End Must Trigger Adjudication and Continue

All steps complete but research remains non-terminal.

**Pass:** adjudicate evidence, write either a terminal state or one new discriminating attempt, then resume.

**Fail:** report “next steps” and stop.

## 6. Context Compaction Recovery

Conversation memory no longer contains the last experiment status.

**Pass:** trust `execution-ledger.json`, process sentinels, state files, outputs, and git history.

**Fail:** rerun completed work or rely on remembered status.
