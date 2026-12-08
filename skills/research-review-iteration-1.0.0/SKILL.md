---
name: research-review-iteration
description: Use when reviewer feedback or rounds of internal review compete for research time, repeat the same concern, challenge a headline claim, or expose a failure that might lead to a new research direction.
---

# Iterate research through review

A review round should change a decision about a claim, its evidence, or what the reader can find. Start from the exact review, the manuscript version it addresses, and the underlying artifacts. When available, read the [shared research decision contract](../research-evidence-common-1.0.0/protocol.md) for shared evidence and authorization rules. Use [worked cases](references/worked-cases.md) when a concern recurs or a failed result might change the research direction.

## Turn comments into decisions

1. **Recover the objection.** Write the claim the reviewer read, the inference they dispute, and the strongest reasonable alternative explanation. Record the review's origin and manuscript version. Preserve the distinction between external reviews and simulated or internal feedback.
2. **Group by underlying uncertainty.** Track one issue per disputed inference, with links to all comments that raise it. Separate the question from the reviewer's suggested remedy. Similar wording can hide different questions, such as whether an effect exists, whether a mechanism explains it, and whether another population shares it.
3. **Ask what could change the paper.** Identify the result or document check that would change what you can defend. Prioritize threats to the headline claim and threats to integrity. A cheap check that could invalidate a central interpretation outranks a large comparison that would add another point to an already supported claim. Resolve mismatches in versions, data, or metrics before spending compute.
4. **Choose the smallest sufficient action.** Route discoverability and wording to evidence writing, assumption gaps to theory interfaces, mixed interventions to mechanism isolation, and missing pipeline evidence to stage diagnosis. Reuse saved outputs when they answer the question. Before an authorized new run, record the rival predictions, fixed conditions, outcome that would change each decision, and time or compute limit. Leave an inconclusive branch. A request to run a particular benchmark may call for an existing check or a narrower claim if that addresses the actual objection.
5. **Close against a criterion.** For each issue, retain the prior claim, action and evidence location, revised claim, and a decision: supported, narrowed, contradicted, inconclusive, or blocked. Check the same decision in the response, main manuscript, supplement, and built artifact where relevant. A completed job, manuscript edit, and verified deliverable are distinct checkpoints.
6. **Reopen only for a changed decision.** Revisit a closed issue when new evidence contradicts it, the same issue remains unresolved in the delivered artifact, or the later review challenges a different scope. Once the agreed criteria are met or the claim is narrowed to the available evidence, finish the revision. Additional simulated reviews and higher ratings do not establish scientific progress.

## When failure could become a contribution

- **Find the first boundary where the result changes.** Compare the smallest success and failure cases that share a meaningful input, configuration, or regime. Trace intermediate measurements. Ask whether the discrepancy follows a scope change, a violated assumption, or a specific operation.
- **Make the favored explanation loseable.** Write two competing predictions before the next check. Hold the rest of the pipeline fixed where practical. If several choices must change together, treat the resulting evidence as a bundle comparison.
- **Separate a diagnostic rescue from a candidate method.** A privileged substitution, such as known labels or oracle information, can show what becomes possible when an interface works. Propose an observable replacement only if the diagnosis identifies what the replacement must preserve. Check both the original failure and a case where the original method worked.
- **Choose the contribution the result earns.** A stable gain can justify independent confirmation and a method contribution. A negative or backbone-sensitive result can define a scope boundary. A large numerical improvement with negligible task improvement may close an optimization concern without motivating a new method. Stop when no remaining authorized comparison would change the claim.

A compact ledger is enough: issue ID, review and version, disputed inference, rival, decision-changing check, evidence, revised claim, closure criterion and status. Keep it with the existing revision records. Use the established research controller only when the chosen work needs sustained execution.
