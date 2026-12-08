---
name: research-theory-interfaces
description: Use when a theorem, population target, complexity bound or error guarantee is being connected to a learned implementation and its assumptions or scope are uncertain.
---

# Check the theory-to-implementation interface

**Decision:** Which conclusion reaches the implemented procedure, under which verified or unverified conditions?

Read the [shared decision contract](../research-evidence-common-1.0.0/protocol.md).

## Inputs

Exact theorem/proposition and proof, assumptions, actual selection and fitting code, cost boundaries, and measurements bearing on the assumptions. A theorem number or a formal-verifier PASS alone is insufficient input.

## Work

1. Map `assumption → mathematical object → implementation operation → available check → remaining gap`. Distinguish a population target from finite-sample calibration, statistical consistency and computational work.
2. For each assumption, classify its observability: production runtime measurement; truth-auditable benchmark quantity; or unobserved population condition. A small active set does not establish a population score-tail assumption.
3. Check the mathematical operations themselves: exact orthogonal projection versus regularized residualization; fixed nuisance set versus data-selected set; training/evaluation separation; and any assumption needed to condition on selection. Do not transfer an exact-projection result to a ridge/robust approximation without a stated bridge.
4. Specify the error event and family. Per-edge type-I error, focal-family FWER, selected-edge FDP and whole-graph FWER have different denominators. A conditional guarantee does not become unconditional because favorable contexts have high precision. Do not derive an exponential intersection law without the needed dependence assumptions.
5. Delimit complexity by all included stages. Add omitted proposal/order/transfer costs separately. Identify parameters held fixed and the event that bounds them; sparse truth alone need not imply sparse discovered width.
6. If formal verification is used, match the encoded statement to the paper and implementation. Record unsupported bridges and admitted assumptions; do not expand proof coverage just to increase a count.

## Output and gates

Produce the assumption map, the strongest supported mathematical statement, and the unsupported transfer in plain language. **Pass** only for the stated implication; empirical assumption checks support an audit, not a theorem of universal validity. **Return** to implementation review on an operator mismatch and to stage diagnosis when a learned interface fails. **Narrow/stop** at a valid conditional theorem or empirical assessment if no authorized evidence closes the bridge. An unproven global guarantee must remain unestablished even when task metrics improve.

## Historical failure to transfer

A favorable focal-null error coexisted with complete-family FWER of one under invalid controls. Another record preserved an exact linear-mode theorem while using empirical nonlinear gates. Neither local success nor the theorem's name licensed general learned-control certification. See [D03 and D05](../research-evidence-common-1.0.0/references/CASE_EVIDENCE.md).
