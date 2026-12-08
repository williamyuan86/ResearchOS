---
name: research-claim-framing
description: Use when a research objective or contribution is vague, a result is being promoted into a stronger claim, or method, engineering and evidence contributions are conflated.
---

# Frame a falsifiable research claim

**Decision:** What observation would distinguish the proposed contribution from its nearest credible alternative?

Read the [shared decision contract](../research-evidence-common-1.0.0/protocol.md). This skill frames claims; it does not authorize a literature survey or experimental campaign beyond the task.

## Inputs

The proposed statement, actual method/configuration, closest comparison, original evidence and its selection history. If only a polished summary exists, frame a provisional claim and identify the decisive missing source rather than assuming the summary is verified.

## Work

1. Express one primary claim with its estimand, population/mechanism, evaluation universe, independent unit and comparison. Replace “better”, “scalable”, “valid” or “robust” with an observable contrast and scope.
2. Identify the nearest competing account. A gain may come from representation, preprocessing, supervision, regularization, decision gates, computational reuse or unequal search effort. State what evidence would disconfirm the favored explanation.
3. Classify each contribution separately: **method** changes an inferential/recovery mechanism; **engineering** preserves semantics while changing work; **evidence** establishes a measured boundary or explains a failure. One experiment can support more than one category but does not make them interchangeable.
4. Locate the nearest prior work using original sources when novelty depends on it. Compare objects, assumptions, mechanism and evidence rather than labels. A missing source or ambiguous metadata remains a gap; no invented citation.
5. Choose the narrowest worthwhile claim supported now. If broader wording changes the required experiment, make that cost explicit before proposing it. Avoid turning a target score or reviewer preference into a hypothesis.

## Output and gates

Return the shared decision record plus a one-sentence claim and the strongest surviving rival. **Pass** when the claim is falsifiable and each contribution has an appropriate evidence type. **Return** to mechanism isolation for confounded attribution, or theory interfaces for unsupported guarantees. **Narrow/stop** when the smaller statement answers the research question and remaining uncertainty would not change it. **Reject** a claim contradicted by observed outcomes without rejecting every possible variant of the method.

## Historical failure to transfer

Improved high-dimensional graphs were initially discussed together with a conditional local-core workload bound. The selected pipeline used a quadratic proposal frontend, so accuracy did not establish end-to-end subquadratic scaling. Separate those claims before choosing supporting experiments. See [D05–D06](../research-evidence-common-1.0.0/references/CASE_EVIDENCE.md).
