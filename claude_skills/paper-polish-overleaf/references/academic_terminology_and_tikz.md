# Academic De-Jargonizing, Zero-Warning LaTeX & Font-Safe TikZ Reference

## 1. Standard Academic Replacements for Engineering / Lab Jargon

Eliminate software-architecture metaphors and internal project nicknames so any domain reviewer grasps the method on first read:

| Avoid (High Cognitive Load / Systems Slang) | Prefer (Standard Statistical / ML / Causal Terminology) |
|---|---|
| `pluggable front end` / `ordering front end` | `causal ordering step` / `interchangeable order estimator` |
| `assessment backend` / `primary backend` | `held-out edge test` / `projected significance test` |
| `exact dense backend` vs. `LSH backend` | `exact pairwise screening` vs. `approximate LSH screening` |
| `original stack` / `native bundle` | `baseline test cascade` / `default configuration` |
| `Rank-Not-Veto Rescue` (catchphrase heading) | `Boundary Candidate Retention` (retaining top-$K_r$ runners-up) |
| `Conditional Hub-Peeling Mode` | `Dominant-Hub Residualization` (regressing out a detected hub) |
| `identifiable bank` / `fresh bank` / `null bank` | `identifiable benchmark` / `independent test graphs` / `null suite` |
| `three lanes (N, L, G)` | `three model families` (nonlinear, linear non-Gaussian, Gaussian) |
| `internally protocol-frozen` / `frozen gate` | `with fixed hyperparameters and random seeds` / `prespecified cutoff` |
| `quota-free shadow runs` / `censored run` | `uncapped ablation runs` / `timed-out or out-of-memory (OOM) run` |
| `development arms (01->04->17->18+A0/JT258)` | State the concrete algorithmic changes in plain words |
| `under A4--A5, A8--A12 and B2--B3` (in prose) | State the plain mathematical conditions; cite `(Supplement Sec. S3)` once |

---

## 2. Overleaf `pdfLaTeX` Zero-Warning Preamble Checklist

Drop these guards at the top of `main.tex` and `supplement.tex` to wipe out the ~40–50 most common Overleaf yellow warnings:

```latex
\RequirePackage{fix-cm}          % Fixes 30+ sub-5pt OT1/OML/OMS font substitution warnings in TikZ figures
\RequirePackage[T1]{fontenc}
\RequirePackage{iftex}
\ifPDFTeX\pdfminorversion=7\fi   % Fixes 'PDF inclusion: found PDF version <1.7>, at most <1.5> allowed'
\documentclass[letterpaper,journal,compsoc]{IEEEtran} % Use 'letterpaper', NOT 'lettersize', in IEEEtran V1.8b
```

### Matching `IEEEtran[compsoc]` Palatino Width Across Engines
Under `pdfLaTeX`, `IEEEtran`'s `compsoc` option (used by IEEE TPAMI) sets **Palatino (`URWPalladioL`)**, which is ~8% wider than Times. Under Unicode engines (`XeLaTeX` / `LuaLaTeX` / `Tectonic`), match it with `TeX Gyre Pagella` so local builds have **identical line breaks and page counts** to Overleaf:

```latex
\ifPDFTeX\else
\usepackage{fontspec}
\setmainfont{texgyrepagella-regular.otf}[
  BoldFont=texgyrepagella-bold.otf,
  ItalicFont=texgyrepagella-italic.otf,
  BoldItalicFont=texgyrepagella-bolditalic.otf]
\setsansfont{texgyreheros-regular.otf}[
  BoldFont=texgyreheros-bold.otf,
  ItalicFont=texgyreheros-italic.otf,
  BoldItalicFont=texgyreheros-bolditalic.otf]
\setmonofont{lmmono10-regular.otf}
\fi
```

### Bookmark-Safe Titles & Section Headings (`hyperref`)
- Line breaks in `\title`: use `\title{First Line\texorpdfstring{\\}{ }Second Line}` so PDF metadata never concatenates `Discovery\\with` into `Discoverywith`.
- Math in `\section` / `\subsection`: wrap every `$...$` as `\texorpdfstring{$d=1000$}{d=1000}` or `\texorpdfstring{T3$'$}{T3'}`.
- Avoid `\texttt{...}` inside `\textbf{...}` when `lmmono10-regular.otf` has no bold face configured (`Font shape TU/lmmono10-regular.otf/b/n undefined`).
- Load `\usetikzlibrary{arrows.meta,bending,calc,decorations.pathreplacing}` in the **preamble**, never inside a local `\begin{figure*}` group (PGF marks the library globally loaded while defining arrow tips locally, breaking subsequent figures!).

---

## 3. Unified Academic Palette & Font-Safe TikZ Rules

Use one cohesive 4-role palette across `Fig. 1` (Problem vs. Method Schematic) and `Fig. 2` (Step-by-Step Pipeline):

```latex
\definecolor{pfNavy}{HTML}{203D59}       % Core structure, final output & primary text
\definecolor{pfBlue}{HTML}{59748D}       % Neutral structural borders & secondary connectors
\definecolor{pfBlueFill}{HTML}{EDF2F6}   % Shared container / neutral summary card fill
\definecolor{pfOrange}{HTML}{B97537}     % Training split (X_tr): ordering & upstream screening
\definecolor{pfOrangeFill}{HTML}{FCF2E6}
\definecolor{pfTeal}{HTML}{1F6E66}       % Disjoint held-out split (X_cert): validation & certified edges
\definecolor{pfTealFill}{HTML}{EAF4F2}
\definecolor{pfRed}{HTML}{A63D40}        % Failure/pitfall highlight (used ONLY in Fig. 1 pitfall panel)
\definecolor{pfRedFill}{HTML}{FDF1F1}
\definecolor{pfMuted}{HTML}{4C5966}      % Subtitles & secondary notes
```

### Three Golden Rules Against TikZ Overflow
1. **Canvas width**: Set `\path[use as bounding box] (0,0) rectangle (17.60, H);` ($\le 17.6\text{\,cm}$ on an $18.1\text{\,cm}$ `\textwidth` two-column page).
2. **Explicit `text width` on every card & subtitle**: If a rectangle spans `w` cm, set `text width = (w - 0.28) cm` on its text node so Palatino wraps cleanly inside the border instead of spilling past the right edge.
3. **Dedicated arrow corridors**: Leave $\ge 0.60\text{\,cm}$ horizontal gap between adjacent pipeline stage boxes whenever placing symbol labels above connecting arrows.
