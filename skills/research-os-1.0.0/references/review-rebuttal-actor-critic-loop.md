# Review–Rebuttal Actor–Critic Loop

This loop models conference review and author response as an auditable actor–critic workflow.

## Roles

- Reviewer Simulator via Gemini:
  - acts as the critic
  - simulates reviewer comments and AC / meta-review judgment
- Rebuttal Writer via Codex:
  - acts as the actor
  - drafts the author response against the critic bundle
- Human expert:
  - audits the full cycle
  - decides whether to revise, rebut, or add experiments

## Suggested Artifact Layout

```text
.research-os/<project>/review-cycles/<cycle_id>/
  manuscript-snapshot.md
  reviewers/
    reviewer-1.md
    reviewer-2.md
    reviewer-3.md
  area-chair.md
  review-summary.json
  openreview-rebuttal.md
  rebuttal-structured.json
  audit-manifest.json
  follow-up-actions.md
```

## Loop

1. Snapshot the manuscript or targeted sections.
2. Run reviewer simulation with Gemini.
3. Materialize reviewer files and AC critique files.
4. Feed the review bundle into `rebuttal-writer`.
5. Generate an OpenReview-style rebuttal file plus structured commitments.
6. If new experiments are required:
   - `experiment-planner` stays the planner
   - Claude Code implements experiment code
7. Human expert audits the cycle before resubmission or deeper revision.

## Non-Negotiables

- reviewer and AC outputs must be separate auditable files
- rebuttal must be a separate OpenReview-style file
- every cycle should have a stable `cycle_id`
- every cycle should preserve machine-readable JSON plus human-readable markdown
