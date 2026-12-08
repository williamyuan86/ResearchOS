# Worked cases for review-driven iteration

Use these examples to decide which reviewer question a proposed action would answer. They illustrate decisions without making claims about a particular manuscript or its acceptance.

| Reviewer concern | Decision |
|---|---|
| A new assessment wins and its statistical contribution is unclear. | Ask separately whether supervision helps under a matched test and whether shared computation preserves decisions. Compare directions at fixed dimension and reference distribution. Assess computational equivalence and runtime in a separate contrast. |
| A pruning rule reduces contamination and worsens final recovery. | Check what required controls were removed along with unwanted ones. Keep a common denominator and account for changes to upstream fitting. |
| A high-dimensional pipeline becomes slow and inaccurate. | Trace retention, filtering, assessment, and time on identical inputs. Compare proposals under a matched budget. Use the first measured loss to prioritize the next intervention. |
| An optimizer frequently reaches its iteration cap. | Check whether a higher cap changes the scientific decision. Record numerical residuals, selected sets, and downstream quality separately. |
| A study finishes across several backbones and gains vary. | Retain all backbone outcomes and narrow the transfer claim to the supported conditions. Check the built revision against length, reference, and rendering criteria before calling it ready. |

For additional worked distinctions, see the [shared casebook](../../research-evidence-common-1.0.0/references/CASE_EVIDENCE.md).

Consider a reviewer who attributes a retrieval gain to a new encoder when the revision also changed candidate filtering and inference budget. Check candidate sets and timing on paired inputs. Reuse a saved fixed-candidate contrast if available. If the encoder and filter can only be evaluated together, state the joint comparison and decide whether encoder-only attribution is essential to the paper. A frozen test of the combined system can answer transfer while leaving attribution open.
