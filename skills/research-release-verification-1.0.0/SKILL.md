---
name: research-release-verification
description: Use when certifying reproducibility, freezing a manuscript or preparing a research release whose source identity, verification tiers, unresolved failures or final entrypoint must be established.
---

# Verify and freeze a research release

**Decision:** What exactly passed, what remains unverified, and which deliverable is authoritative?

Read the [shared decision contract](../research-evidence-common-1.0.0/protocol.md). Use existing build, replay and packaging commands; do not replace them with a new release platform.

## Inputs

Explicit source/version, raw-output/configuration pins, actual verifier code and receipts, environment, compiled documents and archive manifests. Inspect whether a command reads stored state, recomputes a metric or actually fits from raw observations before running it.

## Work

1. Separate verification tiers: byte integrity; saved-decision replay; independently checked metric arithmetic; clean-process raw-observation refit without archived model states; third-party replication. Report only performed tiers, the implementation's independence limits and actual exit codes.
2. Audit counts by assertion type and unique fitted instances. Read-only comparison of old refit captures is not a new refit. Do not repair old failed hashes/exits in place or report a narrow successful subset as an unqualified whole-package PASS.
3. Check verdicts against raw command/exit/output evidence. A zero exit does not prove scientific validity; a correct graph capture does not turn a later nonzero exit into normal completion. Keep process and scientific gates distinct.
4. When a checker is new or modified, validate meaningful failures: changed content, missing fields, unit/universe mismatches, path escapes, nonfinite measurements and incomplete results. Avoid a validator that merely matches the report's own wording. Independent metric implementations or analytic examples are stronger than replaying the same bug.
5. Build in a separate output directory when permitted. Check actual PDF text/coordinates and rendered critical pages, explicit references, table/figure placement and bibliography. Separate harmless warnings from visual defects. Use the task's verified limits; do not inherit one old paper's page count as journal policy.
6. Resolve source dependencies for collaboration and release. Include the chosen root document, referenced inputs, figures/bibliography and required build settings, without unrelated history. Check copied bytes against the authoritative source. For archives, verify member identities/hashes before and after packaging and identify unchanged external evidence dependencies.

## Output and gates

Produce a tiered verification receipt with commands/exits, checked scope, unperformed checks, unresolved failures, input/output identity and final entrypoint. **Pass** each named tier only on its evidence. **Return** on a real mismatch, while preserving the original failure. **Narrow/stop** when only a qualified release is supportable or no further checks are authorized. Freeze the approved bytes; later changes require a new version, not silently rebuilt checksums.

## Historical failure to transfer

Legacy replay and assertion checks executed zero model fits. A pre-existing console-log alias mismatch remained despite later successful scientific-payload checks. The defensible release retained both facts instead of claiming every possible invariant passed. See [D08](../research-evidence-common-1.0.0/references/CASE_EVIDENCE.md).
