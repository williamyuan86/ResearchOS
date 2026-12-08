# Experiment Contract

> Create a new immutable contract for each scientific attempt. Engineering smoke tests must be labeled `ENGINEERING_SMOKE / NOT_A_SCIENTIFIC_GATE`.

## Question
State the one question this attempt answers.

## Hypothesis
State the expected direction and mechanism-specific prediction.

## Intervention
Specify exactly what changes.

## Control
Specify everything that must remain matched or paired.

## Experimental Unit
Episode, snapshot, task, subject, seed, or another explicitly defined unit.

## Baseline Capability Gate
Define the minimum baseline competence required for interpretation.

## Metrics
- Primary: metric, direction, aggregation unit, and statistical test.
- Secondary: supportive outcomes.
- Diagnostic: engineering and mechanism traces that do not determine the gate.

## Pre-registered Gate
Define the exact PASS threshold and any required combination rule before execution.

## Validity Checks
- Input intervention reaches the intended model input.
- Paired state and control variables remain matched.
- Metrics are valid and not silently replaced when unavailable.
- Sample manifest and exclusions are frozen before treatment outcomes are read.

## Expected Cases
- PASS: the effect meets the frozen gate; state the next mechanism test.
- FAIL: the valid result misses the gate; state the rejection or narrowing action.
- INVALID: a verified implementation or data-contract defect invalidates the attempt.
- UNCLEAR: baseline capability, power, or metric sensitivity is insufficient; name one discriminating audit.

## Output Path
outputs/project/experiment/attempt1

## Next Actions
Execute only the branch matching the frozen verdict. A protocol change creates a new contract and attempt directory; it never rewrites this verdict.
