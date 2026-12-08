---
name: research-protocol-governance
description: Use when planning or auditing empirical comparisons whose sampling units, tuning history, confirmation independence, timing boundaries or failure-handling rules determine what the results mean.
---

# Make an interpretable empirical comparison

**Decision:** What comparison will this protocol support, including its selection and resource history?

Read the [shared decision contract](../research-evidence-common-1.0.0/protocol.md). Reuse an existing controller for authorized execution; this skill supplies the scientific contract, not a scheduler.

## Inputs

Raw-input identities and generating/loading process, code/configuration, role-specific seeds and actual library overrides, metrics, cohort design, tuning ledger, hardware clocks and available budget/authorization.

## Work

1. Declare the independent sampling unit and data lineage. Keep datasets, repeated folds, frontends, seeds and edges distinct. Define whether summaries pool counts or average instance metrics and whether uncertainties account for pairing/reuse.
2. Define each metric's estimand, universe and score convention: native scores versus shared-family scores; tie handling; unproposed entries; directed, equivalence-class, skeleton or local-neighborhood output. Select an appropriate comparison rather than treating unlike outputs as identical.
3. Record the development search, objective/gates, allowed exclusions, selection rule and all outcomes. Distinguish internally frozen contracts from third-party registration. Confirm freeze chronology against actual generation/execution records; local timestamps alone do not externally authenticate it.
4. Freeze the selected pipeline before new confirmation inputs. Report comparator provenance, official defaults or tuned settings and unequal search budgets. Zero retuning does not mean a different graph/function family; name exactly which distribution factors changed together.
5. Define X-to-output or kernel timing explicitly, with device synchronization/necessary transfers where relevant, thread/worker counts, cohort and resource sampling. Do not combine quality from one configuration with another clock. A clean-resource observation has its sampling limits.
6. Define completion and scientific gates separately, plus the handling of timeouts, numerical invalidity, contaminated timings and engineering repair. Preserve failed attempts. Gate changes require a new declared attempt; scientific failure is not repaired by relabelling or another seed.

## Output and gates

Return a concise comparison contract, or a retrospective audit naming what can no longer be established. **Pass** when the intended estimand, selection and timing interpretation are supported. **Return** for missing unit/universe definitions or unresolved configuration identity. **Narrow/stop** at descriptive, hardware-specific or fixed-default comparisons when equal tuning or external confirmation is unavailable. An audit failure does not authorize a replacement run.

## Historical failure to transfer

A selected pipeline underwent a large development search while a comparator retained defaults. Later frozen fresh inputs supported that selected pipeline under a precise within-family noise-scale change; they did not erase asymmetric tuning or establish broad mechanism generalization. See [D06](../research-evidence-common-1.0.0/references/CASE_EVIDENCE.md).
