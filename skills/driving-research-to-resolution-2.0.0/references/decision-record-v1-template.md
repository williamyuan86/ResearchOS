# Research Decision Record

## Decision ID
DR-YYYY-MM-DD-NNN

## Date
Use ISO 8601.

## Previous State
Name the prior research state and active experiment.

## Triggering Evidence
List immutable result paths, commits, checkpoint hashes, metrics, and verdicts.

## Validity Assessment
State whether the evidence is scientifically valid, engineering-invalid, protocol-invalid, baseline-floor, baseline-ceiling, or unclear.

## Decision
Choose exactly one:

- continue the same hypothesis with the next discriminating experiment;
- narrow the claim;
- change the mechanism and start a new research line;
- reject the hypothesis;
- pause for a named resource constraint;
- repair a verified engineering defect and create a new attempt.

## Rationale
Explain why this decision follows from the frozen contract. Separate source evidence from inference.

## Rejected Alternatives
Record tempting but invalid alternatives such as moving thresholds, selecting favorable sources after outcomes, or expanding the matrix before a kill test.

## New Frozen Items
List any new claim, gate, source rule, model version, dataset split, metric, or budget that becomes frozen after this decision.

## Next Main Experiment
Name exactly one experiment and the competing explanations it distinguishes.

## Parallel Work
List CPU, GPU, and engineering tracks that can proceed without contaminating the main test.

## Termination Impact
State whether this decision moves the program closer to SUCCESS, CLAIM_NARROWED, HYPOTHESIS_REJECTED, or PAUSED_RESOURCE_LIMIT.
