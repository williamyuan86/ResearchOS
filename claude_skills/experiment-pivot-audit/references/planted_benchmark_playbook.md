# Real-Feature Planted-Mechanism Benchmark Playbook

When end-to-end downstream labels (e.g., image class under domain shift) fail to isolate a structural or statistical estimation module because non-causal proxies predict the label equally well, use this **Real-$X$, Controlled-$Y$** protocol.

---

## 1. Core Design Principles

1. **Preserve Real Covariate Geometry ($X_{\text{real}}$)**:
   - Never fall back to purely isotropic Gaussian $X$ when reviewers ask for domain validation.
   - Use real domain representations (e.g., 150 frozen CLIP concept scores on real images, real transcriptomic TF profiles, or real clinical covariates) standardized on the training split only.
2. **Isolate the Module Under Test**:
   - Feed competing assessment/pruning modules the **exact same training/evaluation fold indices** and **exact same upstream candidate sets** so every difference in `TP` and `FP` comes strictly from the module being evaluated.
3. **Separate Exploratory Pilot from Frozen Confirmation**:
   - Use 1–2 pilot seeds to verify signal-to-noise ratio ($R^2 \approx 0.5\text{--}0.8$) and numerical convergence; then lock the generator, hyperparameters, sample sizes $n$, and $S \ge 20$ confirmation seeds before running confirmation fits.

---

## 2. The 5-Regime Evaluation Matrix

Every confirmation study should cross at least two sample sizes (e.g., $n_{\text{small}}, n_{\text{main}}$) with five complementary regimes:

| Regime | Generative Form (Example with $\|S^*\|=3$ True Parents) | Scientific Question Answered |
|---|---|---|
| **1. Primary Target (Prespecified)** | $Y = f_1(X_{p_1}) + f_2(X_{p_2}) + f_3(X_{p_3}) + \varepsilon$, including at least one zero-linear-correlation term (e.g., $X_{p_2}^2 - 1$) | Does the method recover nonlinear true mechanisms missed by linear/marginal gates? |
| **2. Strong Collinear Proxy** | Same as Regime 1, but each $p_k$ is chosen among real features having $\ge 1$ non-parent neighbor $q_k$ with $\|r(X_{p_k}, X_{q_k})\| \ge 0.80$ | Does held-out conditioning reject strongly correlated domain proxies (`proxy FP rate`)? |
| **3. Out-of-Basis / Interaction** | $Y = X_{p_1} X_{p_2} + 0.6 f_3(X_{p_3}) + \varepsilon$ (outside additive span) | How gracefully does recall/precision trade off under model misspecification? |
| **4. Simple Degenerate (Linear)** | $Y = \beta_1 X_{p_1} + \beta_2 X_{p_2} + \beta_3 X_{p_3} + \varepsilon$ | Does the nonlinear test lose efficiency relative to linear specialists when truth is linear? |
| **5. Pure-Noise Null** | $Y = \varepsilon \perp X$ ($S^* = \emptyset$) | What is the empirical family-wise false-positive rate (`runs with >= 1 FP / S`)? |

---

## 3. Recommended Main-Text Compact Table Layout

Keep the main-text table single-column friendly ($n = n_{\text{main}}$ across the 5 regimes), and put the full $n \times \text{regime}$ breakdown with bootstrap intervals in the Supplement:

```latex
\begin{table}[t]
\centering\footnotesize
\caption{Planted parent recovery on real domain features ($n=1600$, 20 paired seeds; full grid in Supplement). Non-null rows report mean F1 (exact parent-set recovery out of 20 in parentheses); the primary row ($^\star$) also lists pooled TP / FP.}
\setlength{\tabcolsep}{1.6pt}
\begin{tabular}{@{}lrrrrr@{}}
\toprule
Mechanism & Screen & Baseline & Proposed & Comp.~A & Comp.~B \\
\midrule
Additive$^\star$ & 0.316 (0) & 0.796 (2) & \textbf{0.993 (19)} & 0.619 (0) & 0.124 (0) \\
\ \ \emph{Pooled TP / FP} & \emph{60 / 260} & \emph{42 / 3} & \textbf{\emph{60 / 1}} & \emph{42 / 35} & \emph{52 / 895} \\
Proxy ($|r|\ge0.80$) & ... & ... & ... & ... & ... \\
Interact.\ ($ab{+}0.6c$) & ... & ... & ... & ... & ... \\
Linear & ... & ... & ... & ... & ... \\
\midrule
Null ($\ge1$ FP, of 20) & ... & ... & ... & ... & ... \\
\bottomrule
\end{tabular}
\end{table}
```
