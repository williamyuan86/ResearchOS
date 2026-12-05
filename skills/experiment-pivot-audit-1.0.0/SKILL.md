---
name: experiment-pivot-audit
description: >-
  Diagnoses disappointing or noisy domain experiments, audits data leakage and
  confounded baselines, separates downstream proxy metrics from core algorithmic
  estimands, and designs/audits semi-synthetic planted-mechanism benchmarks on
  real domain features with paired bootstrap statistics. Use when experiments
  underperform on real-world/visual/biological tasks, when evaluating whether
  gains come from the core method vs. readout/regularization tricks, or when
  designing controlled ablation/mechanism-recovery studies for a paper.
  触发词：实验不理想、实验诊断、实验破局、剥离伪增益、半合成机制验证、配对统计核查、experiment audit、experiment pivot。
---

# Experiment Pivot & Mechanism Audit (`experiment-pivot-audit`)

## Overview

Turns disappointing, flat, or noisy domain-application experiments into rigorous, publishable scientific evidence without fabricating or cherry-picking results. When a theoretically sound algorithm yields near-zero gain or collapses on a complex downstream domain (e.g., vision, single-cell biology, NLP), the root cause is usually one of three structural mismatches:

1. **Data or Baseline Confounding**: Duplicate file hashes across splits, backbone/head capacity mismatches, or uncredited gains coming from post-hoc regularization/feature standardization rather than the proposed algorithm.
2. **Proxy-Estimand Mismatch**: Evaluating a *structure-learning* or *mechanism-identification* method solely by a downstream prediction metric (such as OOD classification accuracy), where correlated non-causal proxies predict equally well or aggressive invariance filters discard informative features.
3. **Uncontrolled Upstream Bottlenecks**: Comparing two backends when upstream candidate sets, folds, or hyperparameters differ.

This skill guides the agent through a **5-stage diagnostic and pivot workflow** backed by a pure-stdlib CLI (`scripts/exp_audit_cli.py`) for split-leakage verification, ablation-gap decomposition, and paired seed-bootstrap inference.

## Dependencies

- **`uv`**: Used to execute `scripts/exp_audit_cli.py` reproducibly via `uv run` without modifying global Python environments. Read the `uv` skill if `uv` is missing from `PATH`.

## Quick Start

```bash
# 1. Verify zero file-hash or sample-ID leakage across train/val/test splits
uv run scripts/exp_audit_cli.py split-audit \
  --manifest runs/split_manifest.csv \
  --split-col split \
  --id-or-path-col image_path \
  --hash-files \
  --output audits/split_audit.json

# 2. Decompose end-to-end gain across intermediate baselines (catch readout/null illusions)
uv run scripts/exp_audit_cli.py ablation-gap \
  --input runs/method_summary.csv \
  --stages "raw_joint_head,empty_graph_ridge,screened_candidates_only,proposed_method" \
  --metric-col target_macro_acc \
  --output audits/ablation_gap.json

# 3. Compute paired differences, win/tie/loss counts, and 95% bootstrap CIs across seeds
uv run scripts/exp_audit_cli.py paired-stats \
  --input results/confirm-core.csv \
  --seed-col seed \
  --method-col method \
  --metric-col f1 \
  --target-method db_proj \
  --baseline-method orig_backend \
  --group-cols "n,mechanism" \
  --tp-col tp --fp-col fp --fn-col fn \
  --n-boot 10000 \
  --seed 42 \
  --output audits/paired_stats.json
```

## Utility Scripts

All subcommands in `scripts/exp_audit_cli.py` write structured JSON to `--output`, print only a concise status line to stdout, and exit with code `1` on errors or detected data-hygiene red lines (`--fail-on-leakage`).

### 1. `split-audit` — Split Disjointness & File-Hash Deduplication
Checks row counts per split, detects duplicate IDs within or across splits, and optionally hashes underlying files (SHA-256) to catch identical images/documents stored under different filenames across source/validation/target sets.

```bash
uv run scripts/exp_audit_cli.py split-audit \
  --manifest data/splits.csv \
  --split-col split \
  --id-or-path-col filepath \
  --hash-files \
  --output audits/split_hygiene.json
```

### 2. `ablation-gap` — Confounder & Readout Attribution
Computes incremental deltas along a causal chain of baselines (e.g., `joint_head -> standardized_null_readout -> candidate_screen_only -> heldout_pruned_method`) and flags when >70% of an apparent improvement actually comes from changing the readout head, feature subset size, or L2 regularization rather than the proposed structural module.

```bash
uv run scripts/exp_audit_cli.py ablation-gap \
  --input runs/a0_summary.json \
  --stages "cnn_ce_head,empty_graph_ridge,screen_only,pfcd_dbproj" \
  --metric-col accuracy \
  --output audits/attribution.json
```

### 3. `paired-stats` — Paired Seed Bootstrap, Win/Tie/Loss & Exact-Set Recovery
Evaluates paired seeds within each `(group)` cell, outputting target mean, baseline mean, paired delta, seed-level bootstrap 95% CI (`[ci_low, ci_high]`), exact `wins / ties / losses`, and (when `--tp-col`, `--fp-col`, `--fn-col` are provided) pooled `TP / FP / FN` and exact-recovery rate (`fn == 0 and fp == 0`).

```bash
uv run scripts/exp_audit_cli.py paired-stats \
  --input results/confirm.csv \
  --seed-col seed \
  --method-col method \
  --metric-col f1 \
  --target-method DB-Proj \
  --baseline-method Orig \
  --group-cols "n,regime" \
  --tp-col tp --fp-col fp --fn-col fn \
  --n-boot 10000 \
  --seed 2026 \
  --output audits/paired_confirm.json
```

## Workflow

Follow these five stages in order whenever a user asks why an experiment failed or how to build a convincing domain experiment for a paper:

### Stage 1: Data Hygiene & Split-Leakage Audit (Hard Gate)
1. Locate raw data manifests, cached feature matrices, and deduplication code.
2. Run `split-audit` (with `--hash-files` if raw files exist).Watch for classic deduplication bugs such as filtering `row_hash in keep_set` (which still admits multiple copies of the same hash into test splits) instead of deduplicating by unique index.
3. Verify that unsupervised/structural modules receive **training-split rows only**—never validation or target/test features. If leakage is found, **stop**, report exact leaked counts, and fix the split pipeline before analyzing any numbers.

### Stage 2: Strong-Null & Readout Confounder Attribution
Before claiming a positive or negative result on downstream accuracy/error, require four mandatory control baselines sharing the **exact same frozen representation and readout classifier**:
- **Raw end-to-end head** (original jointly trained head, if applicable);
- **Empty-structure / Null baseline** (same feature standardization and ridge/linear readout, zero learned edges/weights);
- **Pre-pruning candidate set** (feeding initial screened features directly to the readout without the core testing/pruning stage);
- **Simple heuristic match** (`TopCorr` or random graph matched to the exact edge/feature count of the proposed method).

Run `ablation-gap` on these baselines.
- If `Empty-structure` beats `Raw head` by +2% while `Proposed` beats `Empty-structure` by +0.02%, **do not attribute the +2% to the proposed method**.
- Check prediction disagreement rate between `Proposed` and `Empty-structure`: if they disagree on >10% of test samples while macro accuracy ties, beneficial and harmful sample flips are canceling out on the aggregate proxy metric.

### Stage 3: Diagnose Proxy-Estimand Mismatch
Inspect *why* the downstream task metric failed to reflect algorithmic advantages:
- **Over-aggressive domain filtering**: Check whether heuristic filters (e.g., rejecting features whose within-class mean shifts across environments) discard genuinely predictive causal features (e.g., "trunk" CLIP score shifting with lighting/pose while still identifying elephants). Never tune filter thresholds post-hoc on test domains.
- **Correlated proxy equivalence**: In observational or mild-shift classification, collinear sibling/proxy features predict labels nearly as well as true causal parents; pruning 92 correlated concepts down to 83 true/cleaner ones may compress representation without raising top-1 accuracy.
- Decide the honest role of the downstream experiment: demote flat end-to-end classification to a **scoped exploratory diagnostic in the Supplement** (with one transparent sentence in the main text), rather than forcing a weak main-text claim.

### Stage 4: Design a Semi-Synthetic Planted-Mechanism Benchmark on Real Domain Features
To evaluate the core algorithm under realistic domain collinearity while having ground-truth structure, read `references/planted_benchmark_playbook.md` and construct a **real-feature planted-response study**:
1. **Keep real domain X**: Extract real high-dimensional features (e.g., 150 frozen CLIP concept scores on NICO++ images, real single-cell expression covariates, or real tabular features) so genuine multi-collinearity (`|r| >= 0.80`), heavy tails, and non-Gaussianity are preserved intact.
2. **Freeze protocol before confirmation**: Fix sample sizes (e.g., $n \in \{800, 1600\}$), number of paired seeds ($\ge 20$), identical upstream candidate sets, and identical train/held-out splits across compared backends.
3. **Span the 5 canonical mechanism regimes** (see `references/planted_benchmark_playbook.md`):
   - *Primary target regime* (e.g., additive nonlinear including symmetric even terms like $x^2$ that defeat linear gates);
   - *Strong-proxy distractor regime* (planting correlated non-causal proxies with $|r| \ge 0.80$ to true parents);
   - *Out-of-model stress regime* (e.g., non-additive pairwise interaction $ab + 0.6c$ to expose precision/recall trade-offs);
   - *Degenerate simple regime* (purely linear mechanism to verify zero regression against linear specialists);
   - *Pure-noise null regime* ($Y \perp X$, measuring empirical false-positive family rate / FWER).

### Stage 5: Paired Statistical Confirmation & Scoped Paper Framing
1. Run `paired-stats` across all regimes and sample sizes, decomposing *which specificplanted component* drove the gain (e.g., `20/20` vs. `3/20` recall on quadratic $x^2$ parents).
2. Present a **compact primary table in the Main Paper** (e.g., primary $n$ across all 5 regimes showing F1, exact parent-set recovery count, and pooled `TP / FP`) and place the full sample-size grid + negative/exploratory downstream results in the **Supplement**.
3. State both the **positive mechanism win** and the **honest boundaries** (interaction precision trade-off, empirical null FWER vs. nominal $\alpha$) side by side.

## Rate Limiting

`scripts/exp_audit_cli.py` performs deterministic local file, hash, and bootstrap computations using the Python standard library only and makes **zero external network or API requests**. No rate limits apply.

## Common Mistakes

1. **Attributing readout/standardization gains to structure learning**: Always compare against an empty-graph / unpruned-candidate readout using the exact same feature normalization and L2 penalty.
2. **Post-hoc threshold tuning on target domains**: Never lower an environment-filter or $p$-value cutoff after peeking at target-domain accuracy and claim a positive transfer result; freeze all thresholds on training/pilot splits.
3. **Hiding out-of-model or pure-noise regimes**: A benchmark that only reports the favorable additive regime looks cherry-picked to senior reviewers. Reporting linear ties, interaction precision trade-offs, and empirical pure-noise FWER builds immediate reviewer trust.
