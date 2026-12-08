# Shared research decision contract

Read this once when using any sibling research skill. Load the casebook only for a relevant failure or provenance question. These are decision aids, not permission to start fits, edit archives, publish, or consume an unlimited budget.

## Evidence and output

Start from observations, actual implementation/configuration, declared contracts, execution receipts and per-instance outputs. Use summaries and reviewer comments as locators. For decisive evidence retain `path + version/commit + hash when available + line/JSON selector + what it establishes`. Mark a statement **observed**, **derived**, **contract-declared**, or **unverified**. A locally recorded timestamp is not an externally authenticated preregistration.

Return a compact decision record, in prose or structured form as the task warrants:

1. **Question and claim:** estimand, population/universe, independent unit, comparator and scope.
2. **Evidence:** decisive source locators and any missing or contradictory input.
3. **Rivals:** explanations resolved and still observationally indistinguishable.
4. **Action:** the smallest authorized read, recomputation, controlled contrast or wording change that can change the decision.
5. **Gate:** observable outcome that would support, narrow or reject the claim.
6. **Closure:** the supported statement, unresolved boundary and exact reopening condition.

Preserve the distinction between a planned action, an actually executed command, a process exit, a parsed result and a scientifically evaluated gate. Do not report one as another.

## Scientific invariants

- Oracle interventions consume truth. Label them post-hoc diagnostics; hold the comparison domain fixed and do not promote them to deployable performance.
- Separate association, controlled attribution, theorem and empirical confirmation. State which is present.
- Conditional validity of a fixed assessment is distinct from learning a valid ordering/adjustment set. Verify the conditioning event instead of inheriting a certificate from a theorem's name.
- Retain tuning history. A selected pipeline versus fixed-default baseline is not an equal-search-budget comparison. Reusing confirmation outcomes for selection makes that bank development evidence.
- Preserve the original denominator when comparing contamination or errors. Dataset, configuration, fold, edge and control incidence are different units. Report pooled counts separately from means of per-instance ratios.
- Missing measurements remain missing. Do not infer absent pre-cap history from a truncated candidate set or substitute a model fit for promised saved-state analysis.
- Keep scientific failures, engineering failures and resource blockers separate. Do not switch seeds, omit failed samples, relax a frozen threshold or overwrite old results to manufacture success. A repair/new attempt must be explicit and preserve prior outcomes.
- Match quality and runtime by input, method/configuration and execution cohort. State the clock boundary, hardware, threading and contamination policy. Sampled resource observations do not prove continuous exclusivity.
- Confidence and generalization cannot exceed the independent units or tested mechanism. A small bank supports descriptive paired differences without a universal advantage claim.
- Hashes establish byte identity. Arithmetic checks establish the checked arithmetic. Formal proofs cover encoded statements. None alone establishes empirical or end-to-end correctness.
- Simulated reviewer ratings are feedback for finding questions, not scientific evidence or acceptance probabilities.

## Finite progress

Before proposing another experiment, name the unresolved explanations, the smallest contrast that distinguishes them, its cost/authorization, and the decision after either outcome. If no possible result changes the decision, reuse evidence or narrow the claim. Respect a zero-fit/read-only instruction even when an experiment would be useful. Existing authorization persists; do not ask again for a permitted routine action.

Close a task when its scoped claim is supported, narrowed or rejected, or when a specific missing resource blocks the discriminating action. Unrelated unanswered questions do not justify endless additional runs. Reopen only on a named inconsistency, new evidence or changed objective.

## Reuse and source boundaries

Use existing project schedulers/build tools. If available and needed, `driving-research-to-resolution` handles authorized long-running execution; systematic debugging handles engineering faults. Do not rebuild those systems here. If a tool is unavailable, preserve the decision record and use an available equivalent without claiming an unperformed check.

For current journal policy, bibliographic metadata or a third-party scientific assertion, consult official guidance or the original work and record the access date. Historical project page limits, counts, parameters and absolute paths in the casebook are case facts, not universal rules.

## References and small checks

- [Casebook](references/CASE_EVIDENCE.md): eight worked examples adapted for public use.
- `python ../research-evidence-common-1.0.0/scripts/check_evidence.py pins MANIFEST.json --root ROOT`: read-only relative-path SHA256 checks. Manifest is a list of `{path, sha256}` objects.
- `python ../research-evidence-common-1.0.0/scripts/check_evidence.py trace ROWS.json --atol TOL`: count/time arithmetic only. Each row has `id`, nonnegative-integer `fn_components`, `total_fn`, nonnegative `stage_seconds`, `fit_seconds`, and `mutually_exclusive: true`; optional FP fields follow the same pattern. Choose timing tolerance before inspecting discrepancies. The declaration of disjointness is not independently proved by this helper.
