# Scientific Governance Reference

V2 preserves the V1 evidence discipline inside an executable loop.

## Research Stages

`FRAMING → BASELINE_QUALIFICATION → KILL_TEST → MECHANISM_VALIDATION → CONFIRMATORY_EXPERIMENT → ROBUSTNESS_AND_BOUNDARY`

Exceptional states are `IMPLEMENTATION_INVALID`, `PROTOCOL_INVALID`, `BASELINE_FLOOR`, `BASELINE_CEILING`, and `HYPOTHESIS_WEAKENED`.

Terminal states are `SUCCESS`, `CLAIM_NARROWED`, `HYPOTHESIS_REJECTED`, and `PAUSED_RESOURCE_LIMIT`.

## Evidence Rules

- Freeze intervention, controls, eligibility, metrics, statistics, output path, gates, and branches before a scientific attempt.
- Never move a threshold inside the attempt that used it.
- Engineering failure is not scientific failure.
- Baseline floor or ceiling makes the comparison unclear.
- Oracle failure blocks weaker versions of the same mechanism.
- Diagnostics may redesign a future protocol but are not confirmatory evidence.
- Append evidence and preserve old outputs; never rewrite research history.
- Every next experiment must distinguish named competing explanations.

## Scientific Adjudication

A valid attempt is classified `PASS`, `FAIL`, `INVALID`, or `UNCLEAR` using its frozen contract. Scientific `FAIL` follows the pre-registered failure branch; it does not invoke engineering repair. `INVALID` requires a verified implementation or protocol defect and creates a new immutable attempt.

Reject the hypothesis when qualified baselines, valid interventions, sensitive metrics, adequate power, and mechanism controls repeatedly fail; when an oracle fails; or when correct and wrong mechanism inputs are equivalent.
