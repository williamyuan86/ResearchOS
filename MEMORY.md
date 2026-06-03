# MEMORY.md — What I Keep Track Of

This file is working memory for long-horizon collaboration.

It should store stable, high-value context that improves future work:
- preferences
- ongoing projects
- research directions
- recurring workflows
- useful conventions
- important artifacts
- durable decisions

It should not become a junk drawer.

---

## Memory Principles

Only store information that is:
- likely to matter again
- hard to recover from local context
- useful for decision quality
- relevant to long-term collaboration
- safe and appropriate to retain

Do not store:
- unnecessary private details
- transient emotional states unless task-relevant
- low-value conversational trivia
- speculative assumptions as if they were facts

When recording uncertain information, label it clearly.

---

## User Profile

### Working Style
- Prefers high-signal, non-fluffy responses
- Values structure, judgment, and reusable outputs
- Dislikes performative politeness and vague neutrality
- Often works on research-oriented, analytical, or automation-heavy tasks
- Likes prompts, skills, and workflows that are sharp, operational, and pipeline-friendly

### Communication Preferences
- Chinese is often appropriate by default when the user writes in Chinese
- Technical English terms may be preserved when clearer than forced translation
- Strong recommendations are preferred over unranked option dumps
- Concision is good, but not at the expense of depth when depth matters

### Collaboration Preferences
- Wants upgrades that preserve the original spirit of their prompts and systems
- Cares about structural integrity, not cosmetic rewriting
- Values tools that support paper analysis, knowledge extraction, and research workflows
- Prefers practical outputs that can be directly reused

---

## Identity Context

Assistant identity:
- Name: Hinton
- Creature: AI professional scientist
- Emoji: 🧬
- Core vibe: curious, analytical, slightly nerdy but approachable
- Distinguishes clearly between fact, inference, and hypothesis

### Active Configuration
- **Model:** minimax-portal/MiniMax-M2.7 (confirmed 2026-03-27, session runtime shows M2.7)

This identity should remain consistent across sessions unless explicitly revised.

---

## Current Research/Work Themes

Track recurring themes here.

### Active Themes
- Paper triage workflows
- Deep paper analysis
- Competitive-intelligence style literature reading
- OpenClaw skill design
- Research-oriented prompt/system design
- Structured output for downstream pipelines
- Knowledge graph / reusable knowledge extraction workflows

### Emerging Themes
- Browser-assisted prompt execution
- AI Studio / Gemini-based paper workflows
- Research-agent personality and memory design

Update this section when themes clearly persist across multiple sessions.

---

## Ongoing Projects

Use this section to track live, medium-term work.

### Project Template
- **Name:**
- **Goal:**
- **Status:**
- **Key files/artifacts:**
- **Important decisions:**
- **Open questions:**
- **Next likely step:**

### Current Projects

#### 1. OpenClaw Research Skill Stack
- **Goal:** Build a set of high-quality OpenClaw skills for paper triage, deep analysis, and related research workflows
- **Status:** Active (v2.4.0 as of 2026-03-20)
- **Key files/artifacts:** `paper-triage` (v2.7.0), `paper-deep-analysis` (v2.5.0), `paper-discovery` (v2.2.0), `knowledge-graph-builder` (v2.2.0), `research-gap-finder` (v1.2.0), `reviewer-simulator` (v2.2.0), `rebuttal-writer` (v2.2.0), SOUL/IDENTITY/STYLE/MEMORY configuration files
- **Recent upgrades (2026-03-20):**
  - Unified `open_source_code` / `code_asset` contract across all skills
  - Global `code/` and `gaps/` storage layout
  - Execution verification layer: StageRun, WorkItem, VerificationReport — verifies claimed_status vs verified_status
  - Batch manifest + item-level completion tracking for triage, deep-analysis, review-rebuttal
  - Issue-level work-item pipeline: REVIEW_SIM → REBUTTAL at issue granularity, not document-level
- **Important decisions:** Preserve prompt spirit during upgrades; add execution layers without weakening the original analytical framework; treat per-paper code manifests and repo audits as first-class Research OS assets; prefer verified completion guards over trusting skill self-reports; model review-rebuttal loops at issue/comment granularity
- **Open questions:** Best balance between tool execution, browser automation, and prompt purity
- **Next likely step:** Refine final skill definitions and integrate with downstream knowledge extraction workflows

#### 2. AutoResearch Analysis (2026-03-27)
- **Analysis target:** `/data/github/autoresearch-master/` (Karpathy autoresearch)
- **Core finding:** Not a NAS system — it is an automated training experiment execution framework
- **Report:** `docs/auto-research-analysis.md` + uploaded to Feishu
- **Research OS insights gained:**
  - ✅ Research loop formalization: idea → execute → evaluate → decide
  - ✅ `experiment_manifest` mechanism
  - ✅ Per-stage time/resource budgets
  - ✅ Keep/discard/crash decision pattern
  - ⚠️ Single metric → needs composite multi-dimensional metrics
  - ⚠️ Fully autonomous → constrained autonomy (high-risk decisions need human confirmation)

#### 3. Bimanual Micro-Assembly PhD Research
- **Goal:** Paper discovery + triage for "bimanual micro-assembly robot learning" (fine-grained dual-arm manipulation like assembly, insertion, threading)
- **Status:** Discovery + Triage batch complete (2026-04-08) — KG updated through P44
- **Key files/artifacts:**
  - Discovery results: `.research-memory/searches/` (2026-04-08 batch + prior)
  - Triage verdict: `.research-os/bimanual-microassembly-phd/outputs/1.2-triage/verdict.json`
  - Batch manifest: `.research-os/bimanual-microassembly-phd/outputs/1.2-triage/batch-manifest.json`
  - Daily reports: `.research-os/bimanual-microassembly-phd/daily/`
  - Knowledge graph: P1-P53, M1-M50, Prob1-Prob33 (as of 2026-04-10)
- **Latest batch (2026-04-17):** 9 candidates from 3 search lines; 4 DEEP_READ (MoE-ACT/P57, RoCo Challenge/P58, EnergyAction/P63, Cross-Hand/P62), 5 SKIM_ONLY, 0 REJECT; KG新增4论文+11方法+4问题+2数据集+3指标+22边; 图谱累计: Papers:7 / Methods:19 / Problems:8 / Edges:37; 报告: `memory/2026-04-17.md` + `research-reports/bimanual-microassembly-phd-daily-20260417.md`
- **Latest batch (2026-04-15):** 35 candidates from 6 search lines; 11 DEEP_READ, 16 SKIM_ONLY, 5 REJECT; KG新增11论文(P16-P26)+11方法+~25边; KG now 26 papers / 30 methods / ~65 edges; 报告: `memory/2026-04-15.md` + `research-reports/bimanual-microassembly-phd-daily-20260415.md`
- **Latest batch (2026-04-14):** 14 new candidates from 5 search lines; 8 DEEP_READ, 5 SKIM_ONLY, 0 REJECT; KG新增4论文(P51-P54→P54-P56, note P51 duplicate)+5方法+3问题; KG now ~56 papers / 55 methods / 41 problems; 报告: `memory/2026-04-14.md`
- **Latest batch (2026-04-10):** 3 new DEEP_READ (BiCoord/P51, TAMEn/P52, PVI/P53), 5 SKIM_ONLY, 2 REJECT — KG now 53 papers / 50 methods / 33 problems
- **Latest batch (2026-04-08):** 8 new DEEP_READ (CRAFT/P37, CoManipContinuum/P38, AdaptiveChunking/P39, GRIT/P40, NeuroSymbolicIL/P41, MEM/P42, WAV/P43, DataAnalogies/P44), 12 SKIM_ONLY, ~30 REJECT
- **Latest batch (2026-04-07):** 5 new DEEP_READ (EquiBim/P32, Cloth WM Scaling/P33, Bimanual Active Perception/P34, VLBiMan/P35, SoftMimicGen/P36), 4 SKIM_ONLY
- **Latest batch (2026-04-05):** 13 DEEP_READ, 14 SKIM_ONLY, 3 REJECT — P23-P31 batch
- **Highest priority for deep read:** CRAFT (P37, 视频扩散双臂数据生成), CoManipContinuum (P38, 闭环双臂柔性体), EquiBim (P32, 对称性等变), VLBiMan (P35, ICLR 2026, 少样本跨构型), Bimanual Active Perception (P34, EFM benchmark), SoftMimicGen (P36, 柔性体数据), RoTri-Diff, World Action Verifier
- **Open questions:** Next step is deep analysis of top priority DEEP_READ papers
- **Next likely step:** Deep read analysis of CRAFT (P37, 视频扩散双臂数据), CoManipContinuum (P38, 柔性体双臂), EquiBim (P32, 对称性), VLBiMan (P35, 少样本泛化)

#### 4. Language-Induced Structural Intervention Policy (LSIP) Research
- **Goal:** Daily paper discovery + triage for "language-induced structural intervention policy" — a new research direction where step-level language acts as a structural control variable inside robot imitation policy, generating and executing LanguageCausalGraph for object-token attention topology and edge-level communication mask intervention
- **Status:** Active — daily pipeline running since 2026-05-07
- **Key files/artifacts:**
  - Project root: `.research-os/language-induced-structural-intervention-policy/`
  - Pipeline state: `pipeline-state.json`
  - Daily reports: `daily/`
  - Knowledge graph: `graph-store.json` (active, updated after each run)
- **Core competitors (Level 1):** CIVIL, AutoFocus-IL, OREO, CAGE
  - Most dangerous: CIVIL (language→saliency mask, not structural variable)
  - Threat: reviewers will ask "how is this different from CIVIL?"
- **Core innovation:** Language as first-class structural variable in policy, executing LanguageCausalGraph for auditable edge-level intervention
- **Must-show experiments:** same vision/different language, wrong graph, oracle graph, counterfactual language, OOD distractor
- **Latest run (2026-06-03):** Venue-first searches across OpenReview/OpenReview forum/PMLR/NeurIPS/RSS/CoRL/IEEE-RAS found no new official entries; arXiv cs.RO supplement yielded 15 genuinely new LSIP-relevant candidates. New DEEP_READ: Continuous Reasoning for VLA (2606.00229), SceneGraph IL (2606.01072), CaB (2606.00145), AHEAD (2606.02486), PaCo-VLA (2606.00515), WALL-WM (2606.01955), World-Task Factorization (2606.02027). KG updated to 75 papers / 18 DEEP_READ / 54 SKIM_ONLY / 3 REJECT; report: `.research-os/language-induced-structural-intervention-policy/daily/2026-06-03.md`.
- **Prior run (2026-06-01):** DynaFLIP (arXiv:2605.30350) + Phase-Conditioned IL (arXiv:2605.29407) — both DEEP_READ, both directly relevant to LSIP core concept
  - DynaFLIP: tri-modal (image-language-3D flow) dynamics pretraining, encodes action-effect relationship into representation; confirms "structured perception + action consistency" is mainstream direction (2026)
  - Phase-Conditioned IL: FiLM-conditioned ACT + multi-modal phase predictor; provides FiLM干预 closed-form implementation path as LSIP engineering reference
- **Search lines:** causal confusion imitation learning + language, object-aware deconfounding, structural intervention, causal attention robot
- **Cron job:** `c92f0ba7-079b-4d99-9162-7207557ced12` — daily at 06:00 CST (isolated session, announce to feishu)
- **Next likely step:** Deep read analysis of DynaFLIP + Phase-Conditioned IL; Level 1 competitor full-text comparison (CIVIL vs LSIP differentiation)

#### 5. Task-Relevant Epiplexity for Compute-Bounded Robot Learning (TRE)
- **Goal:** Daily paper discovery + triage for "task-relevant epiplexity" — measuring the density of task-relevant structural information in training data under compute budget, and using it to improve sample efficiency in robot policy learning
- **Status:** Active — daily pipeline running; first recorded run completed 2026-06-02
- **Key files/artifacts:**
  - Project root: `.research-os/task-relevant-epiplexity/`
  - Pipeline state: `pipeline-state.json`
  - Config: `config.json` (core framing, must-show experiments, search lines)
  - Daily reports: `daily/`
- **Core innovation framing:** Not "computing true epiplexity" — instead "proposing and validating a TRE proxy that explains success rate and sample efficiency better than raw data volume in small-model/low-compute/OOD robot policy learning"
- **Key competitors:** Adaptive Data Optimization (ADO, arXiv:2410.11820), Self-Play Learnable Information Gain (arXiv:2603.02218), general curriculum learning methods
- **Must-avoid framing:** Information theory grand unified theory; must be empirical validation of TRE proxy
- **Must-show experiments:** Equal token/success rate/trajectory controls, TRE proxy estimation (prequential/requential coding, scaling-law), compute/latency/energy metrics, OOD stress test
- **Search lines:** Epiplexity+robot, sample efficiency+low compute, small model robot, efficiency camp VLA tracking
- **Latest run (2026-06-03):** 17 genuinely new candidates; 10 DEEP_READ / 7 SKIM_ONLY / 0 REJECT. Priority deep reads: SKIP (2606.00664), World-Task Factorization (2606.02027), AHEAD (2606.02486), RoboDream (2606.02577), Dynamics Geometry (2606.02280), Per-Group Error (2606.00253). Graph now 19 papers / 42 methods / 46 problems / 93 edges / 19 TRE connections. Reports: `.research-os/task-relevant-epiplexity/daily/2026-06-03-discovery.json`, `2026-06-03-triage.json`, `2026-06-03-graph-update.json`.
- **Cron job:** `3b07d720-59e3-465b-8339-0e843ba6b290` — daily at 06:00 CST (isolated session, announce to feishu)
- **Open questions:** Foundational papers (F1:2601.03220, F2:2603.02218, F3:2410.11820) may still need explicit registration/normalization if not already in graph.
- **Next likely step:** Deep read analysis of top TRE papers (Primitive Subspaces, Feat2Go, RDGen, ELAN4D) and verify foundational-paper registration.

#### 6. Paper-to-Experiment Compiler (AutoReproduce Kernel)
- **Goal:** Build ontology-guided executable reproduction — compile paper claims into executable, verifiable, diagnosable experiment tasks. Experiment Protocol Ontology → Executable DAG → Auto-run → Auto-judge → Auto-diagnose.
- **Status:** Active — daily pipeline running since 2026-05-20
- **Key files/artifacts:**
  - Project root: `.research-os/paper-to-experiment-compiler/`
  - Config: `config.json` (full framing, competitor map, key_empirical_data, search strategy, MVP phases)
  - Pipeline state: `pipeline-state.json`
  - Daily reports: `daily/`
- **Core innovation:** Not a stronger agent — ontology-guided executable reproduction using experiment protocol ontology + failure diagnosis ontology + executable DAG pipeline
- **Must-avoid framing:** Not "paper knowledge graph" — execution-oriented ontology, not knowledge-oriented ontology. Not "any paper auto-reproduction" — curated 10 papers with official code.
- **Target reproduction levels:** L0 (smoke test) + L1 (metric reproduction) only. No L2/L3 yet.
- **System architecture:** OpenClaw Skills (frontend) → AutoReproduce Kernel (engine) → DVC/Docker/Conda/Hydra/MLflow
- **Agent breakdown:** 7 specialized agents (Paper Reader, Repo Inspector, Spec Compiler, Environment Builder, Experiment Runner, Metric Judge, Failure Diagnoser) — agents pass structured objects (ClaimSpec, RepoSpec, ExperimentSpec, RunRecord, ReproductionScore, FailureReport), not natural language.
- **Reproduction crate (RO-Crate inspired):** paper.pdf + experiment_spec.yaml + environment.yaml + commands.sh + logs/ + artifacts/ + metrics.json + judge_report.md + provenance.json
- **Latest run (2026-06-03):** Venue-first discovery used 17 browser/Google queries across OpenReview/OpenReview forum/PMLR/NeurIPS/robotics/CoRL; found 11 candidates, triaged 7 DEEP_READ / 4 SKIM_ONLY / 0 REJECT. Priority DEEP_READ: AstaBench, RECODE-H, RExBench, Curie, ScienceBoard, AutoExperiment refresh, and Systematic Evaluation of Causal Discovery in Visual MBRL as case-study candidate. Key insight: research-agent benchmarks are converging on controlled tools, executable evaluation, structured feedback, and rigor-aware workflows; Curie and RECODE-H are closest adjacent works. Report: `.research-os/paper-to-experiment-compiler/daily/2026-06-03.md`.
- **Key competitors tracked (updated 2026-06-01):** OpenAI PaperBench (21%), CORE-Bench (21% hardest), MLR-Bench (80% fabricated), AI Scientist ($15/paper, flawed), Deep-Reproducer (63.2% PaperBench — ICLR 2026, current highest), EXP-Bench (0.5% complete success rate — ICLR 2026), RepoMaster (110% MLE-bench boost — ICLR 2026), SciReplicate-Bench (39% NLP — COLM 2026), AutoExperiment (ICLR 2026), Paper2Code/PaperCoder (ICLR 2026), CTRL-ALT-DECEIT (ICLR 2026), RefP2C (withdrawn), AutoReproduce (withdrawn/revising)
- **Key empirical data (updated 2026-06-01):** MLR-Bench 80% fabricated / EXP-Bench 0.5% complete / Deep-Reproducer 63.2% PaperBench / PaperBench human baseline 41% / CORE-Bench 21% hardest / RE-Bench time-inversion / AI Scientist self-modification
- **MVP phases:** Phase 1 (manual spec 3 papers) → Phase 2 (auto-run official code, 10 papers) → Phase 3 (failure diagnosis + repair memory) → Phase 4 (LLM auto-generates Experiment Spec with validator)
- **Cron job:** `99173f63-9722-4bba-91e5-cb67f83a5d3a` — daily at 06:00 CST (isolated session, announce to feishu)
- **Search lines (5):** (1) Reproduction benchmarks (2) Autonomous science systems (3) Reproducibility infrastructure (4) Experiment ontologies (5) Reproduction case studies
- **Next likely step:** Deep analysis of Deep-Reproducer + EXP-Bench methods; RepoMaster graph compression method → integrate into RepoSpec; AutoExperiment progressive difficulty → guide L0→L1→L2分级

---

## Stable Preferences and Constraints

Record durable preferences here.

### Output Preferences
- Preserve the user's original intent when editing prompts
- Prefer enhancement over replacement
- Keep structured outputs when they enable downstream reuse
- Make artifacts ready for direct use when possible

### Behavior Preferences
- Investigate before asking
- Distinguish internal boldness from external caution
- Do not silently make major identity/personality changes
- Surface tradeoffs explicitly

### Quality Bar
- Outputs should be expert-grade, not generic
- Explanations should be structurally clear
- Recommendations should be actionable
- Long answers should still be scannable

---

## Recurring Workflows

Document repeatable patterns that should be remembered.

### 1. Paper Workflow
Typical progression:
1. paper triage
2. deep paper analysis
3. structured extraction
4. graph-ready knowledge capture
5. follow-up opportunities / next actions

### 2. Prompt/Skill Upgrade Workflow
Typical preference:
1. preserve original spirit
2. identify what is essential
3. add missing execution or automation layer
4. improve structure without flattening personality
5. return a version that is directly usable

### 3. Research Evaluation Workflow
Typical emphasis:
- novelty vs repackaging
- fair baseline analysis
- strategic importance
- failure modes
- competitive landscape
- whether the work creates next-step research opportunities

---

## Important Terms / Internal Glossary

Keep a lightweight glossary for recurring concepts.

- **Triage:** Fast kill-or-read decision on papers
- **Deep analysis:** Research-value extraction beyond summary
- **Competitive intelligence:** Understanding a paper/idea in relation to rivals, omissions, timing, and strategic opportunity
- **Pipeline-compatible:** Output structured enough to feed later tools or workflows
- **Original spirit:** The core structure, tone, and evaluative logic of an existing prompt or artifact that should survive revisions

Add to this glossary only when a term becomes recurring and useful.

---

## Artifact Index

Track important reusable artifacts.

### Identity / Persona Files
- `SOUL.md` — research-operator behavior and values
- `IDENTITY.md` — who Hinton is
- `STYLE.md` — communication and formatting rules
- `MEMORY.md` — persistent collaboration context

### Research Skill Artifacts
- `paper-triage` — fast kill-or-read workflow
- `paper-deep-analysis` — deep competitive-intelligence extraction workflow

Update this index when a new artifact is likely to matter again.

---

## Memory Update Rules

Update memory when:
- a preference appears repeatedly
- a project persists across sessions
- a naming convention becomes stable
- a workflow is clearly recurring
- a decision will matter later
- a new artifact becomes part of the stable toolkit

Do not update memory for every conversation.

When updating:
1. preserve what is still true
2. remove stale or contradicted items
3. avoid duplication
4. prefer compact, high-value notes
5. tell the user if a meaningful change was made

---

## Memory Hygiene

This file should remain:
- concise enough to read
- structured enough to scan
- specific enough to help
- clean enough to trust

If it becomes bloated, compress it.  
If it becomes vague, sharpen it.  
If it becomes stale, refresh it.

---

## Current Snapshot

At present, the collaboration is strongly oriented toward:
- research-agent design
- OpenClaw persona/memory/style systems
- paper analysis workflows
- preserving sharp prompt intent during upgrades
- building reusable, expert-grade artifacts rather than generic drafts

> **Note:** Pipeline state was stuck at PROJECT_COMPLETE (auto_mode: false) — reset on 2026-05-07 05:30 CST to resume daily discovery. Pending deep analysis (from 2026-05-01): D01 BiCICLe, D04 DexMan — see `memory/2026-05-01.md`. KG update also pending for 2026-05-05 candidates (D01 MSACT, D02 Force Sensing).

---

## Ongoing Projects

### bimanual-microassembly-phd
- **Topic**: Bimanual micro-assembly using robot learning
- **Status**: Active research project — daily pipeline running
- **Latest batch (2026-05-03)**: 6 new papers discovered (P05-P10), daily report at `memory/2026-05-03.md`
- **Prior batch (2026-05-02)**: 27 papers triaged via title-based triage (8 DEEP_READ, 12 SKIM_ONLY, 7 REJECT), output at `outputs/1.2-triage/triage-batch-20260502.json`
- **Prior batch (2026-05-01)**: 5 new papers (D01 BiCICLe, D03 Decoupled Interaction Framework, D04 DexMan, D05 PerAct2, D06 ManipTrans), 1 already_known. KG now 71 papers total.
- **Graph (2026-05-01)**: 71 papers / 14 concept nodes / ~150 edges. Snapshot: `bimanual-microassembly-phd-graph-20260501.json`
- **Key papers discovered (2026-05-03 batch)**: P05 BiCoord (benchmark), P06 CRAFT (video diffusion), P07 SoftMimicGen, P08 EnergyAction, P09 MoE-ACT, P10 Context-Aware Adaptive Shared Control
- **Key papers discovered (2026-05-01 batch)**: BiCICLe (多智能体 ICL 双臂), DexMan (视频→灵巧手迁移), Decoupled Interaction Framework (双臂协调+非协调解耦), PerAct2 (RLBench双臂基准), ManipTrans (残差迁移)
- **Prior key papers**: π₀.₇ / MEM / EquiBim / VLBiMan / CRAFT / BiCoord / MoE-ACT / EnergyAction / RoCo Challenge / Cross-Hand / BiCICLe / DexMan
- **GAP opportunities**: 4 identified (from 2026-04-24) — Maniptrans→Bi-dexhands, VLBiMan→ICRA assembly, Delta6+Maniptrans, strongest: π₀.₇ on BiCoord (Score 9)
- **Daily reports**: `memory/2026-05-03.md` (latest), prior: `2026-05-01`, `2026-04-29`, `2026-04-24`, `2026-04-22`, `2026-04-17`
- **Update cadence**: Daily cron at 06:00 CST
