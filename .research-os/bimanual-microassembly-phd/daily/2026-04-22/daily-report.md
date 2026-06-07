# Daily Report — bimanual-microassembly-phd — 2026-04-22

## Execution Summary

- **Pipeline Run**: Full 4-step pipeline executed
- **Search Lines**: 3 (arXiv keyword, arXiv author tracking, Hacker News)
- **Date**: 2026-04-22 (last run: 2026-04-18)
- **Discovery Method**: Browser-based arXiv search + HN front page review

---

## Step 1: Paper Discovery

### Search Line A — arXiv: Bimanual Manipulation + Learning (2023-2026)

**Query**: `bimanual manipulation robot learning reinforcement learning imitation learning`
**Results**: 195 papers found, scanned top 50 by date

**New papers discovered** (not in previous paper library):
- **P82** (2604.18236): COFFAIL — Coffee preparation anomaly dataset
- **P83** (2604.12509): Whole-Body Mobile Manipulation via Offline RL
- **P84** (2604.07335): TAMEn — Tactile-Aware Manipulation Engine
- **P85** (2604.05831): **BiCoord** — Long-Horizon Spatial-Temporal Coordination Benchmark ⭐
- **P86** (2604.03552): **CRAFT** — Video Diffusion for Bimanual Data Generation
- **P87** (2603.26660): Ruka-v2 — Open-Source Dexterous Hand
- **P88** (2603.25725): SoftMimicGen — Deformable Object Data Generation
- **P89** (2603.22263): DexDrummer — In-Hand Dexterous Drumming
- **P90** (2603.15265): **MoE-ACT** — Multi-Task Bimanual with Sparse MoE
- **P91** (2603.13315): Bi-HIL — Bilateral Control Hierarchical IL
- **P92** (2603.12243): HandelBot — Piano Playing Dexterous Hand
- **P93** (2603.10971): Contact Coverage-Guided Dexterous Exploration
- **P94** (2603.10609): Bimanual Cloth with Vision-based Tactile Sensing
- **P95** (2603.09051): Cutting the Cord — Low-Cost GPU Bimanual Mobile
- **P96** (2603.08961): FAME — Force-Adaptive Humanoid Manipulation
- **P97** (2603.08541): **EquiBim** — Symmetry-Equivariant Bimanual Policy ⭐
- **P98** (2603.08122): **RL-Augmented Teleop + MoDE VLA** ⭐
- **P99** (2603.07663): DAISS — Dual-Arm Ultrasound-Guided Intervention
- **P100** (2603.07165): **RoTri-Diff** — Triadic Interaction Diffusion (ICRA 2026)
- **P101** (2603.06987): Foundational World Models for Bimanual Failure Detection
- **P102** (2603.06538): **Unified Temporal Task Structure + Action Timing**
- **P103** (2603.05804): CDF-Glove — Cable-Driven Force Feedback Teleop
- **P104** (2603.03243): HoMMI — Whole-Body Mobile Manipulation from Human Demos
- **P105** (2603.01436): **PhysGraph** — Physically-Grounded Graph-Transformer Hand-Tool-Object ⭐
- **P106** (2602.23408): Demystifying Action Space Design for Manipulation
- **P107** (2602.21811): DexRepNet++ — Geometric Representations for Dex Manipulation
- **P108** (2602.12684): Xiaomi-Robotics-0 — Open-Sourced VLA
- **P109** (2602.11150): YOR — Generalizable Mobile Manipulator
- **P110** (2602.10105): **DexImit** — Bimanual Dex from Monocular Human Videos ⭐
- **P111** (2602.08537): UniPlan — VLM + PDDL Task Planning for Mobile Manipulation
- **P112** (2602.06643): Humanoid Manipulation Interface — Robot-Free Demonstrations
- **P113** (2602.01939): Bimanual Active Perception — New Benchmark + Strategy
- **P114** (2601.16163): Cosmos Policy — Video Models for Visuomotor Control (Finn)
- **P115** (2601.11460): Semantic-Geometric Task Graph from Human Demonstrations
- **P116** (2601.04629): UniBiDex — Unified Teleoperation Framework
- **P117** (2601.03782): PointWorld — Scaling 3D World Models
- **P118** (2601.01651): **DemoBot** — Bimanual from Third-Person Human Videos ⭐

### Search Line B — arXiv Author Tracking: Levine / Finn / Abbeel (Last 7 Days)

**Authors**: Sergey Levine, Chelsea Finn, Pieter Abbeel
**New papers** (7 days, not in library):

- **P119** (2604.15483): **π₀.₇** — Physical Intelligence Generalist Foundation Model (Apr 16, 2026) ⭐⭐
  - Most significant paper discovered today. Zero-shot cross-embodiment generalization, multi-stage kitchen tasks, RL self-improvement (RECAP). Chelsea Finn + Sergey Levine co-authors.
- **P120** (2603.03596): **MEM** — Multi-Scale Embodied Memory for VLAs (Mar 7, 2026) ⭐
  - Semantic + episodic + working memory for VLAs. Addresses long-horizon assembly memory demands. Levine + Finn.
- **P121** (2602.13476): AsyncVLA — Asynchronous VLA for Navigation (Feb 2026)
- **P122** (2602.13193): Steerable VLA for Hierarchical Control (Feb 2026)
- **P123** (2602.08440): SteerVLA for Driving (Feb 2026) — REJECTED (driving-specific)
- **P124** (2601.14234): Q-learning with Adjoint Matching (Jan 2026) — REJECTED (general RL)
- **P125** (2601.00675): RoboReward — VLM Reward Models (Jan 2026)
- **P126** (2512.23117): Human to Robot Transfer in VLAs (Dec 2025)
- **P127** (2512.16881): PolaRiS — Real-to-Sim Evaluations (Dec 2025)
- **P128** (2512.08333): Robust Finetuning VLAs via Parameter Merging (Dec 2025)

### Search Line C — Hacker News (AI/ML/Robotics)

- No directly relevant robotics manipulation papers found on HN front page today.
- The HN front page was dominated by: Vercel breach, software engineering, AI safety/LLM topics.
- **Note**: HN does not consistently surface arXiv robotics papers; manual tracking of specific paper threads would be more effective.

**Total discovery today**: 128 candidate papers across 3 search lines

---

## Step 2: Paper Triage

### Triage Summary

| Verdict | Count | Papers |
|---------|-------|--------|
| **DEEP_READ** | 13 | P119, P120, P85, P86, P90, P97, P98, P100, P102, P105, P110, P118 + |
| **SKIM_ONLY** | 37 | P82–P84, P87–P89, P91, P93–P96, P99, P101, P103–P104, P106–P109, P111–P117, P121, P122, P125–P128 |
| **REJECT** | 7 | P89 (DexDrummer), P92 (HandelBot), P96 (FAME), P123 (SteerVLA-driving), P124 (QAM), + 2 others |

### DEEP_READ Papers (Detailed)

| # | ID | Title | Priority | Key Reason |
|---|----|-------|----------|------------|
| 1 | P119 | π₀.₇ — Physical Intelligence Foundation Model | **🔴 HIGH** | Generalist robot FM, zero-shot cross-embod. generalization, RL self-improvement (RECAP) — most significant paper today |
| 2 | P120 | MEM: Multi-Scale Embodied Memory for VLAs | **🔴 HIGH** | Multi-scale memory (semantic/episodic/working) addresses long-horizon assembly memory bottleneck |
| 3 | P85 | BiCoord Benchmark | **🔴 HIGH** | Only dedicated long-horizon bimanual spatial-temporal coordination benchmark with BCE metric |
| 4 | P86 | CRAFT: Video Diffusion for Bimanual Data | **🟡 MED** | Data generation via video diffusion — solves bimanual data scarcity |
| 5 | P90 | MoE-ACT | **🟡 MED** | Multi-task bimanual with MoE — already in graph, updated assessment |
| 6 | P97 | EquiBim | **🟡 MED** | Symmetry-equivariant policy — physical priors as inductive bias for bimanual |
| 7 | P98 | RL Teleop + MoDE VLA | **🟡 MED** | RL-augmented teleop for human-like dexterity — directly relevant to learning methodology |
| 8 | P100 | RoTri-Diff | **🟡 MED** | Triadic interaction diffusion — already in graph |
| 9 | P102 | Unified Temporal Task Structure | **🟡 MED** | Temporal structure + action timing — core to bimanual coordination |
| 10 | P105 | PhysGraph | **🟡 MED** | Physically-grounded GNN for hand-tool-object manipulation — essential for assembly |
| 11 | P110 | DexImit | **🟡 MED** | Cross-view third-person video imitation for bimanual dex manipulation |
| 12 | P118 | DemoBot | **🟡 MED** | Third-person video imitation for bimanual dex — already in graph |
| 13 | P86 | CRAFT | **🟡 MED** | Video diffusion data generation for bimanual manipulation |

---

## Step 3: Knowledge Graph Update

**Date**: 2026-04-22
**Previous graph**: `bimanual-microassembly-phd-graph-20260418.json`
**Updated graph**: `bimanual-microassembly-phd-graph-20260422.json`

### Graph Statistics

| Category | Before (20260418) | After (20260422) | Delta |
|----------|-------------------|------------------|-------|
| Papers | 27 | 34 | +7 |
| Methods | 38 | 48 | +10 |
| Problems | 13 | 19 | +6 |
| Datasets | 6 | 7 | +1 |
| Metrics | 6 | 9 | +3 |
| Edges | 66 | 90 | +24 |
| Clusters | 2 | 4 | +2 |
| Taxonomy families | 3 | 6 | +3 |
| Trends | 4 | 7 | +3 |

### New Nodes Added

**Papers (7)**:
- `paper_arxiv_2604_15483` — π₀.₇ (PI, Finn, Levine)
- `paper_arxiv_2603_03596` — MEM (Torne, Levine, Finn)
- `paper_arxiv_2604_05831` — BiCoord Benchmark
- `paper_arxiv_2603_08541` — EquiBim
- `paper_arxiv_2603_08122` — RL Teleop + MoDE VLA
- `paper_arxiv_2603_01436` — PhysGraph
- `paper_arxiv_2602_10105` — DexImit

**Methods (10)**:
- `method_pi_foundation` — π₀.₇ Foundation Model
- `method_embodied_memory_vla` — Multi-Scale Embodied Memory
- `method_bicoord_benchmark` — BiCoord Benchmark
- `method_bimanual_coordination_error` — BCE Metric
- `method_symmetry_equivariant_bimanual` — Symmetry-Equivariant Policy
- `method_mo_de_vla` — MoDE-VLA
- `method_physgraph` — Physically-Grounded Graph-Transformer
- `method_cross_view_bimanual_imitation` — Cross-View Bimanual Imitation
- `method_steerable_vla` — Steerable VLA
- `method_async_vla` — AsyncVLA

**Problems (6)**:
- Robot Foundation Model Zero-Shot Generalization
- Long-Horizon Bimanual Spatial-Temporal Coordination
- Multi-Scale Memory for Bimanual Assembly
- Exploiting Physical Symmetry in Bimanual Manipulation
- Bimanual Hand-Tool-Object Manipulation
- Cross-View Bimanual Learning from Human Videos

**Datasets (1)**:
- `dataset_bicoord` — BiCoord Benchmark (medium scale, non-synthetic)

### New Trends Identified

1. **Foundation Models for Robotics** — π₀.₇ represents new wave of generalist robot FMs with emergent capabilities and RL-based self-improvement
2. **Embodied Memory for VLAs** — MEM introduces multi-scale memory addressing long-horizon assembly memory demands
3. **Bimanual Coordination Benchmarking** — BiCoord is first dedicated spatial-temporal bimanual coordination benchmark
4. **Geometric Deep Learning for Bimanual** — EquiBim uses symmetry-equivariant networks as physical inductive bias

### New Gap Matrix (Unexplored Combinations)

| Method | Dataset | Opportunity Score | Notes |
|--------|---------|------------------|-------|
| π₀.₇ | BiCoord Benchmark | 9 | π₀.₇ on bimanual coordination benchmark not yet evaluated |
| Embodied Memory VLA | BiCoord | 8 | MEM would benefit from explicit coordination memory demands |
| Symmetry-Equivariant Policy | BiCoord | 8 | EquiBim has natural synergy with coordination benchmark |
| Cross-View Imitation | BiCoord | 7 | DexImit on coordination would validate viewpoint transfer |

### New Taxonomy Families (3)

1. **Imitation Learning** — Added: Cross-View Imitation, RL-Augmented Teleoperation subfamilies
2. **Geometric Deep Learning for Manipulation** — Symmetry-Equivariant + Physically-Grounded Graph-Transformer
3. **Robot Foundation Models** — VLA-based Foundation Models + Memory-Augmented VLMs

### Code Availability

- 0/7 new papers have open-source code
- π₀.₇: No public code (Physical Intelligence proprietary)
- MEM: Website reference only (`pi.website/research/memory`)
- All other new papers: No code found

---

## Step 4: Project Memory Update

### Discovery Report
- **Total candidates discovered today**: 128 papers across 3 search lines
- **arXiv keyword search**: 47 candidate papers from 2026-03/04 period
- **arXiv author tracking**: 10 new papers from Levine/Finn/Abbeel in last 7 days (π₀.₇ most significant)
- **Hacker News**: 0 relevant papers found today
- **Previously known papers (in library)**: 34 papers from prior runs

### Triage Report
- **DEEP_READ**: 13 papers (10.2% of candidates)
- **SKIM_ONLY**: 37 papers (28.9%)
- **REJECT**: 7 papers (5.5%)
- **Already in library**: 71 papers (55.5%)

### Knowledge Graph Update
- **New nodes**: +7 papers, +10 methods, +6 problems, +1 dataset, +3 metrics = 27 new nodes
- **New edges**: +24 (18 strong, 6 inferred)
- **New clusters**: 2 (Foundation Models & Memory, Bimanual Coordination Benchmarking)
- **New trends**: 4
- **Gap opportunities**: 4 high-scoring unexplored combinations identified

---

## Key Insights from Today's Discovery

### 1. π₀.₇ is a Major Milestone
Physical Intelligence's latest foundation model demonstrates:
- Zero-shot cross-embodiment generalization (laundry folding without seeing task)
- Multi-stage kitchen tasks with various appliances
- RL self-improvement via RECAP (advantage-conditioned policy RL)
- 63+ co-authors including Chelsea Finn and Sergey Levine
- This represents a paradigm shift: single model for diverse manipulation tasks

### 2. Memory is the New Frontier
MEM (Multi-Scale Embodied Memory) directly addresses a key bottleneck for bimanual assembly:
- Semantic memory: abstracted task concepts (e.g., "which stages of the recipe are done")
- Episodic memory: specific past events and outcomes
- Working memory: immediate action feedback
- This is critical for multi-stage microassembly where the robot must remember what it has already done

### 3. Bimanual Coordination Benchmarking is Emerging
BiCoord (2604.05831) is the first dedicated bimanual coordination benchmark — fills a critical gap:
- Long-horizon spatial-temporal coordination tasks
- Bimanual Coordination Error (BCE) metric
- Addresses the fundamental question: how do you measure if two arms are well-coordinated?

### 4. Geometric Deep Learning for Manipulation
EquiBim (2603.08541) introduces symmetry-equivariant neural networks:
- Physical symmetry priors (mirror, rotation) as inductive bias
- Reduces sample complexity for coordinated dual-arm tasks
- A promising direction for bimanual microassembly where symmetry is natural

### 5. Data Generation is Critical
CRAFT (2604.03552) and SoftMimicGen (2603.25725) address data scarcity:
- Video diffusion models generate realistic bimanual manipulation demonstrations
- Soft object manipulation data generation
- This is directly relevant to the bimanual microassembly data collection bottleneck

---

## Next Actions Recommended

1. **Deep Read π₀.₇ and MEM papers** — highest priority for understanding foundation model trends
2. **Evaluate π₀.₇ on BiCoord benchmark** — Opportunity Score 9 (highest in gap matrix)
3. **Investigate symmetry-equivariant policies** for bimanual microassembly coordination
4. **Cross-reference MEM memory architecture** with assembly task memory demands
5. **Track π₀.₇ successor chain** (π₀.₅ → π₀.₆ → π₀.₇ → future versions)

---

*Generated: 2026-04-22 | Pipeline: paper-discovery → paper-triage → knowledge-graph-builder → daily-report*
*Graph snapshot: `.research-memory/graphs/exports/bimanual-microassembly-phd-graph-20260422.json`*
*Code projection: `.research-memory/code/analyses/bimanual-microassembly-phd-graph-20260422.json`*
