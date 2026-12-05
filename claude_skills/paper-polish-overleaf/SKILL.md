---
name: paper-polish-overleaf
description: >-
  End-to-end top-tier manuscript refiner and Overleaf release packager. Mines
  buried selling points from supplemental material, removes self-defeating prose,
  designs intuitive problem-vs-method schematic Fig. 1 and de-duplicates Fig. 2
  with unified color semantics, strips software/lab jargon to reduce reviewer
  cognitive load, invokes reference-audit on .bib files, losslessly merges
  collaborator Overleaf zips, audits target-font compilation logs and PDF
  bounding-box overflows, and builds verified Full + Incremental Overleaf
  packages. 触发词：打磨论文、挖掘附录卖点、降认知成本、去黑话、修复Overleaf越界、合并Overleaf版本、paper polish、overleaf package。
---

# Manuscript Refiner & Overleaf Packager (`paper-polish-overleaf`)

## Overview

Transforms a technically dense or overly defensive LaTeX draft into a clear, high-impact, zero-flaw submission package ready for top venues (e.g., IEEE TPAMI, NeurIPS, ICML, JMLR). It addresses six recurring reasons strong papers get rejected or bogged down in review:

1. **Buried Selling Points & Self-Defeating Tone**: Leaving decisive ablations, speedups, calibration proofs, or hyperparameter controls buried in a 50-page supplement while repeating defensive disclaimers at the end of every paragraph.
2. **Unintuitive Figures & Conceptual Duplication**: Opening with abstract boxes instead of a concrete `Fig. 1` showing *why the problem is hard*, *how existing methods fail*, and *how the proposed method works*—or repeating the same toy motif in `Fig. 2` with clashing colors.
3. **Crushing Reviewer Cognitive Load**: Inventing software-engineering slang (`front-end`, `back-end`, `stack`), slogan headings, leaked sweep IDs (`01->04->JT258`), mismatched `Stage II` vs. `Stage 2` numbering, and raw assumption-code soup (`A5–A12, B1–B4`).
4. **Silent Citation or Collaborator-Merge Errors**: Unchecked `.bib` metadata errors or accidentally overwriting a co-author's Overleaf edits.
5. **Font-Metric Mismatches Between Local Preview and Overleaf**: Testing TikZ boxes and narrow tables in Times locally while Overleaf's `IEEEtran[compsoc]` (`pdfLaTeX`) compiles in ~8–10% wider Palatino (`URWPalladioL`), causing hidden text overflows and 40+ font/hyperref/PDF warnings.

## Dependencies

- **`reference-audit`** (`bibcheck-ref`): **Required** for Stage 4 `.bib` authenticity and metadata verification against OpenAlex / CrossRef / DBLP / arXiv. Always invoke `reference-audit` rather than reimplementing citation lookup.
- **`uv`**: **Required** to run `scripts/paper_polish_cli.py` reproducibly (`uv run` for stdlib subcommands; `uv run --with pymupdf` for `pdf-audit`). Read the `uv` skill if `uv` is not on `PATH`.

## Quick Start

```bash
# 1. Scan .tex sources for self-invented jargon, stage mismatches, and raw math in headings
uv run scripts/paper_polish_cli.py jargon-scan \
  --tex-dir main_project \
  --max-hits-per-rule 20 \
  --output audits/jargon_scan.json

# 2. Lint .bib formatting (duplicate venue years, missing/uncited keys) alongside reference-audit
uv run scripts/paper_polish_cli.py bib-lint \
  --tex-dir main_project \
  --bib-file main_project/refs.bib \
  --output audits/bib_lint.json

# 3. Parse compilation .log for Overfull boxes, sub-5pt CM font warnings, hyperref & PDF warnings
uv run scripts/paper_polish_cli.py log-audit \
  --log-file main_project/main.log \
  --output audits/log_audit.json

# 4. Audit compiled PDF margins/gutters/fonts and render 220-DPI PNGs for visual inspection
uv run --with pymupdf scripts/paper_polish_cli.py pdf-audit \
  --pdf main_project/main.pdf \
  --render-dir audits/rendered_pages \
  --dpi 220 \
  --pages all \
  --output audits/pdf_audit.json

# 5. Verify collaborator preservation and build Full + Incremental Overleaf .zip packages
uv run scripts/paper_polish_cli.py overleaf-pack \
  --main-dir main_project \
  --supp-dir supplement_project \
  --baseline-zip collaborator_v125.zip \
  --out-dir overleaf_release \
  --version-tag v129 \
  --output audits/package_manifest.json
```

## Utility Scripts

All five subcommands in `scripts/paper_polish_cli.py` write structured JSON to `--output`, keep terminal stdout to one status line, and exit with code `1` on errors.

### 1. `jargon-scan` — Cognitive-Load & LaTeX Hygiene Scanner
Detects non-comment occurrences of systems slang (`front-end`, `back-end`, `original stack`), internal lab phrases (`protocol-frozen`, `identifiable bank`, `three lanes`, `shadow runs`), Roman vs. Arabic stage mismatches (`Stage II` mixed with `Stage 2`), 4-digit comma inconsistencies (`1,600` mixed with `1000`), and raw `$` math inside `\section`/`\subsection` titles lacking `\texorpdfstring`.

### 2. `bib-lint` — Deterministic `.bib` Formatting & Cross-Check
Complements `reference-audit` by checking that every `\cite{...}` key exists in `.bib`, listing uncited `.bib` entries, and catching duplicate conference years such as `booktitle={...(NeurIPS 2023)}, year={2023}` or redundant `Preprint, arXiv:...` notes (pass `--fix-in-place` to normalize duplicate parenthetical years safely).

### 3. `log-audit` — Zero-Warning TeX Log Classifier
Parses `.log` files (from `pdflatex`, `xelatex`, `lualatex`, or `tectonic --keep-logs`) and groups every error and warning into actionable buckets (`overfull_hbox`, `cm_sub5pt_font_substitutions`, `hyperref_pdfstring_math`, `pdf_version_inclusion`, `unused_global_options`, `undefined_refs_or_citations`) with exact LaTeX preamble fixes.

### 4. `pdf-audit` — Bounding-Box Overflow Detector & Page Renderer
Executed via `uv run --with pymupdf`: verifies page count, embedded fonts (catching accidental Times vs. Palatino width discrepancies), `??` strings, per-page Figure/Table/Algorithm locations, line-level left/right margin or column-gutter breaches, and renders PNGs to `--render-dir` so the agent can inspect every figure and table visually with `read_file`.

### 5. `overleaf-pack` — 3-Way Manifest Check & Full/Delta Zip Builder
Compares `main_dir` against `--baseline-zip` (collaborator baseline) and optional `--prev-zip`, flags any baseline file missing from `main_dir`, updates `SOURCE_MANIFEST.json` SHA-256 hashes if present, builds clean Full and Incremental Overleaf `.zip` packages (stripping `.aux/.log/.out/.bbl/.blg`), verifies every archive with `zipfile.testzip()`, and writes a complete manifest JSON.

## Workflow

Read `references/academic_terminology_and_tikz.md` before editing `.tex` or TikZ files, then execute these six stages sequentially:

### Stage 1: Mine Buried Selling Points & Rebalance Tone
1. Audit every section of the Supplemental Material against the Main Paper across **four pillars**:
   - **Theory**: Separating counterexamples (e.g., succeeding when classical faithfulness fails), exact finite-sample special cases, or formal machine-checked lemmas.
   - **Method & Computation**: Exact algebraic identities, matrix-inversion / algorithmic speedups (with zero accuracy loss), and numerical stability guards.
   - **Main Recovery & Null Calibration**: Analytical power-curve agreement, frozen vs. unfrozen false-positive rates (FWER), and precision on valid conditioning sets.
   - **Hyperparameter & Regime Controls**: Synthesize scattered sensitivity sweeps (capacity caps, $n/d$ ratios, heteroscedastic noise $\kappa$, solver iterations, pruning alternatives) into **one dedicated main-text subsection + compact summary table** (`Table` of Control Axis / Tested Range / Key Finding), and promote a compact key-results table for flagship domain experiments to the Main Paper while keeping full multi-$n$ grids in the Supplement.
2. **Eliminate self-defeating prose**: Never exaggerate or alter a single number, but stop appending 2–3 sentences of legalistic caveats to every experimental paragraph. State positive empirical wins clearly where earned, and consolidate scope boundaries into a structured, honest **Limitations** section.

### Stage 2: Visual Motivation (`Fig. 1`) & Pipeline De-duplication (`Fig. 2`)
1. **`Fig. 1` (Opening Motivation Schematic)**: Translate the paper's opening thesis directly onto a shared concrete schematic (e.g., 3 side-by-side panels on the same graph/example):
   - *(a) Why the problem is structurally/statistically hard*;
   - *(b) How standard methods operate and get trapped*;
   - *(c) How the proposed method operates on the exact same instance*.
2. **De-duplicate `Fig. 2` (Method Pipeline)**: Check whether `Fig. 2` repeats `Fig. 1`'s problem-motivation panel. Remove any duplicated toy panel so `Fig. 2` focuses exclusively on the **left-to-right step-by-step algorithmic workflow and theorem-to-step mapping**.
3. **Unify Color Semantics & Enforce Font-Safe Widths**: Use the exact same restrained academic palette across `Fig. 1` and `Fig. 2` (see `references/academic_terminology_and_tikz.md`), and give **every multi-word TikZ node an explicit `text width`** with $\ge 10\%$ horizontal margin so wider fonts (such as Palatino) never overflow card borders.

### Stage 3: Subtract Cognitive Load (De-Jargonize)
1. Run `jargon-scan` on `main_project` to inventory all non-standard terms.
2. Replace software-engineering slang (`front-end`, `back-end`, `stack`), self-invented catchphrases, and internal sweep codes (`01->04->JT258`) with standard mathematical/statistical terms (see conversion table in `references/academic_terminology_and_tikz.md`).
3. Unify step numbering (`Steps 1–4`) identically across Abstract, Introduction, `Fig. 2`, `Algorithm 1`, Theory, and Experiments.
4. Replace raw assumption codes in prose (`under A5–A12 and B1–B4`) with plain-English statistical conditions (*uniform score concentration, parent signal margin, group-Lasso compatibility*), citing the supplement ledger once in parentheses.

### Stage 4: Reference Audit & Lossless Collaborator Merge
1. Invoke the **`reference-audit`** skill (`bibcheck-ref`) on `refs.bib` to verify that every cited work exists and its title, authors, year, venue, and DOI match authoritative records. Hard-stop and fix any ghost or misattributed entry.
2. Run `bib-lint` (with `--fix-in-place` if needed) to strip duplicate conference years (`(NeurIPS 2022), 2022`) and verify 100% citation-key consistency between `main` and `supplement`.
3. If the user provides a collaborator's Overleaf `.zip`, diff every file against your base before overwriting: **preserve 100% of collaborator edits** in Abstract, Introduction, Limitations, and Conclusion unless the user explicitly asks to revise them.

### Stage 5: Target-Font Compilation, Zero-Warning Logs & Pixel Inspection
1. **Match Overleaf's exact font metrics**: Check `\documentclass`! For example, `\documentclass[letterpaper,journal,compsoc]{IEEEtran}` uses **Palatino (`URWPalladioL`)** under Overleaf `pdfLaTeX`—which is 8–10% wider than Times! If compiling locally with `xelatex` / `lualatex` / `tectonic`, set `\setmainfont{texgyrepagella-regular.otf}` (open-source Palatino metric twin) inside `\ifPDFTeX\else ... \fi` so local pagination and line wraps match Overleaf 1-to-1.
2. **Apply standard zero-warning preamble guards** (see `references/academic_terminology_and_tikz.md`): `\RequirePackage{fix-cm}`, `\ifPDFTeX\pdfminorversion=7\fi`, `letterpaper` (not `lettersize` on `IEEEtran V1.8b`), and `\texorpdfstring{...}{...}` in titles/section headings.
3. Compile both `main.tex` and `supplement.tex` with `--keep-logs` (probing `pdflatex` $\to$ `xelatex` $\to$ `lualatex` $\to$ `tectonic` if a specific compiler is absent).
4. Run `log-audit` and `pdf-audit`, then **visually inspect every rendered figure/table PNG using `read_file`**. Fix any micro-collision, wrapped 1-line subtitle, or `Overfull \hbox` until warnings and margin breaches both hit **0**.

### Stage 6: Build Verified Overleaf Full & Incremental Packages
Run `overleaf-pack` to produce:
- **Full Main Overleaf `.zip`** and **Full Supplement Overleaf `.zip`**;
- **Incremental Update `.zip` (and unpacked folder)** relative to the collaborator's baseline `.zip` (and relative to the user's previous upload if applicable);
- A clear `UPDATE_GUIDE.md` listing exact changed/new files and upload instructions.

## Rate Limiting

`scripts/paper_polish_cli.py` performs purely local AST/regex, `.log`, `.pdf`, and `.zip` operations with **zero network calls**. Upstream API rate limits apply only when invoking the external `reference-audit` skill, which handles its own pacing.

## Common Mistakes

1. **Validating TikZ figures in Times when the journal compiles in Palatino**: Always inspect `pdf-audit`'s `embedded_fonts` list and test with `TeX Gyre Pagella` / `pdfLaTeX` Palatino before shipping `IEEEtran[compsoc]` manuscripts.
2. **Placing TikZ nodes without `text width` inside fixed rectangles**: Under `\path[use as bounding box]`, unwrapped text silently spills past card borders and even page margins without triggering a TeX `Overfull \hbox` warning—visual PNG inspection via `pdf-audit` + `read_file` is mandatory.
3. **Leaving `\usepackage{fontspec}` unguarded in `supplement.tex`**: Always wrap `fontspec` inside `\RequirePackage{iftex}` + `\ifPDFTeX\else ... \fi` so both `pdfLaTeX` and Unicode engines on Overleaf compile out of the box.
