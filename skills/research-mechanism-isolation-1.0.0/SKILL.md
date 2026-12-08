---
name: research-mechanism-isolation
description: Use when a gain or failure has several plausible causes, an ablation changes multiple factors, or numerical and task-level behavior are being treated as the same result.
---

# Isolate a mechanism with a discriminating contrast

**Decision:** Which explanations does the current contrast actually separate?

Read the [shared decision contract](../research-evidence-common-1.0.0/protocol.md).

## Inputs

The competing mechanisms, actual arm definitions and code, saved intermediate representations, per-instance outcomes, numerical diagnostics and comparison costs. Recover the actual settings rather than trusting arm names.

## Work

1. Build a short factor table covering input/split, proposal family, representation, supervision, nuisance/control set, optimizer/refit state, penalty, effective dimension, reference/tail, decision gate and computation strategy. Mark every changed factor.
2. If several factors change, label the result as a bundle effect. Use an existing matched comparison first. If execution is authorized, choose the smallest factorial or controlled replacement whose possible outcomes discriminate named rivals. Shared inputs and unchanged downstream code do not guarantee equal realized testing families or thresholds.
3. Separate semantic and computational contrasts. Compare shared computation with a direct implementation of the *same* statistic before claiming a speedup without changed decisions. Declare tolerance and timing boundary; an expensive end-to-end wrapper is not the kernel clock.
4. For a direction or statistic claim, hold nuisance residualization, regularization, dimension and tail/reference convention fixed where possible. If two legitimate tests require different references, retain that difference and use a matched-dimension contrast for the isolation question; do not force an invalid reference just to match labels. If that contrast is already saved and answers the scoped claim, close rather than adding a redundant comparison. A remaining frozen-versus-group comparison answers an assessment-bundle question unless its other factors are separately controlled.
5. For pruning, audit both retained requirements and removed hazards on the original contexts. Identify which true roles were removed in benchmark diagnostics. Regression/marginal association alone does not distinguish a common cause from a collider. Missing historical active/rescue identities cannot be recreated faithfully by fitting a new mask. If the arm also refits an upstream mask, explicitly retain that refit as a competing explanation: aggregate removal/error counts cannot separate its effect from the pruning rule, and a nonconvergence fraction alone cannot identify its contribution.
6. Treat coefficient convergence, support/set agreement, graph agreement and task quality as separate outputs. Report the actual stopping rule, residual and reference iterate. A finite longer run is not a known optimum; a graph-quality plateau is not support-recovery consistency.

## Output and gates

Return the factor table, controlled estimand, matched evidence and remaining confounders. **Pass** an attribution only at the contrast's scope. **Return** for unresolved changed factors or missing intermediate state. **Reject** only when an observed result meets the claim's stated rejection criterion or contradicts the scoped mechanism. Failure to pass a support/significance gate can remain inconclusive; it does not establish no effect. **Stop/narrow** if saved comparisons answer the question; otherwise propose one bounded comparison and specify decisions after either outcome, not an open grid.

## Historical failures to transfer

A collider proxy removed needed common parents and worsened false positives despite reducing descendant contamination (D02). A favorable one-versus-five-dimensional comparison also changed statistical reference; a later fixed-one-dimensional comparison isolated supervised direction learning (D01). Shared-solver equivalence and numerical convergence were separate questions (D07). See the [casebook](../research-evidence-common-1.0.0/references/CASE_EVIDENCE.md).
