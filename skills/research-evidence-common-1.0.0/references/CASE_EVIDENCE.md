# Research decision cases

The examples below adapt prior research decisions for public use. They illustrate the decision process and do not present experimental results for a particular paper.

| Case | Initial interpretation | Better check | Supported conclusion |
|---|---|---|---|
| D01 | A new test improves accuracy because it learns a nuisance direction. | Match dimension, reference distribution, and residualization. Test computational equivalence separately. | Attribute gains only to factors isolated by the contrast. |
| D02 | A pruning rule reduces contamination and therefore improves adjustment. | Track removed required controls as well as removed contaminants. Keep optimizer refits visible as a rival explanation. | Removal counts can expose a defective proxy even when the downstream effect of each change is unresolved. |
| D03 | A calibrated local test guarantees control over an adaptively selected full graph. | Match the error event and test family to the assumptions of the guarantee. | Report local calibration and end-to-end validity separately. |
| D04 | Approximation alone causes a drop in end-to-end recovery. | Track candidate retention, filtering, assessment, and runtime on the same inputs. Inspect the score and candidate universe in each arm. | If both scoring and proposals changed, attribute the observed difference to the combined change. |
| D05 | An accurate high-dimensional implementation validates an end-to-end complexity bound. | Locate the stage where the proof starts and account for the cost of the implementation's preceding stages. | A conditional core bound and empirical recovery gain answer different questions. |
| D06 | Testing a selected configuration on fresh data makes tuning budgets equal. | Preserve selection history, the frozen baseline, and the exact distribution change. | A confirmation study supports the selected comparison within the tested scope. |
| D07 | Stable output shows optimization convergence. | Measure optimizer residual, selected-set agreement, and task metrics under a matched iteration sweep. | A downstream stability question can close while optimality and support recovery remain open. |
| D08 | Successful replay assertions count as independent refits. | Inspect what the verifier loads and what computation it performs. Reconcile the process and numerical receipts. | State exactly which layers were checked and which required saved state. |
