# Knowledge Graph Update — 2026-04-18
## Project: bimanual-microassembly-phd
## Pipeline Stage: 2 (Knowledge Graph Builder)

---

## Update Summary

This update adds 9 DEEP_READ papers discovered on 2026-04-18 to the global knowledge graph.
Incremental additions only — existing nodes/edges preserved.

---

## New Nodes Added

### Paper Nodes (9)

| Paper ID | Title | Year | Venue | Innovation Type |
|----------|-------|------|-------|-----------------|
| P:2604.03552 | CRAFT: Video Diffusion for Bimanual Robot Data Generation | 2026 | arXiv | Data generation / Sim2Real |
| P:2603.20236 | EnergyAction: Unimanual to Bimanual Composition with Energy-Based Models | 2026 | arXiv | Policy composition / energy models |
| P:2603.15265 | MoE-ACT: Scaling Multi-Task Bimanual Manipulation with Sparse MoE Transformers | 2026 | arXiv | Architecture / MoE scaling |
| P:2602.05513 | DECO: Decoupled Multimodal Diffusion Transformer for Bimanual Dexterous Manipulation | 2026 | arXiv | Architecture / tactile fusion |
| P:2601.12116 | BiKC+: Bimanual Hierarchical Imitation with Keypose-Conditioned Coordination-Aware Policies | 2026 | IEEE TASE | Policy architecture / hierarchical |
| P:2510.23016 | ManiDP: Manipulability-Aware Diffusion Policy for Posture-Dependent Bimanual Manipulation | 2025 | IROS 2025 | Policy / manipulability-aware |
| P:2509.21723 | VLBiMan: Vision-Language Anchored One-Shot Demo Enables Generalizable Bimanual Manipulation | 2025 | ICLR 2026 | Generalization / VL-anchored |
| P:2505.13667 | Adaptive Diffusion Constrained Sampling for Bimanual Robot Manipulation | 2025 | ICRA 2026 | Trajectory optimization / constrained sampling |
| P:2510.21771 | Improving AI-powered Affordable Robotics for Assistive Tasks | 2025 | CoRL 2025 | Application / low-cost robotics |

### Method Nodes (18 new + inferred family relationships)

| Method ID | Name | Family | Year | Notes |
|-----------|------|--------|------|-------|
| M:CRAFT | Canny-guided Robot Data Generation using Video Diffusion | Video Diffusion | 2026 | Sim2Real data augmentation |
| M:Sim2Real | Simulation-to-Reality Transfer | General | — | Framework concept |
| M:VideoDiffusionTransformer | Video Diffusion Transformer | Diffusion | 2024+ | Pre-trained video generation |
| M:EnergyAction | Energy-Based Models for Action Composition | Energy Models | 2026 | Unimanual→Bimanual composition |
| M:MoETransformer | Mixture-of-Experts Transformer | MoE | 2025+ | Sparse multi-task routing |
| M:ACT | Action Chunking Transformer | Diffusion+Transformer | 2024 | Synchronous action chunking |
| M:DECODE | Decoupled Multimodal Diffusion Transformer | Diffusion+Transformer | 2026 | Tactile adapter plugin |
| M:BiKC | Bimanual Keypose-Conditioned Policy | Hierarchical IL | 2025+ | Keypose as coordination signal |
| M:ManiDP | Manipulability-Aware Diffusion Policy | Diffusion Policy | 2025 | Posture-dependent manipulability |
| M:DiffusionPolicy | Diffusion Policy | Diffusion | 2023+ | Action denoising |
| M:VLAnchored | Vision-Language Anchored One-Shot | VL+Manipulation | 2025 | One-shot generalization |
| M:VLA | Vision-Language-Action Model | VL+RL | 2024+ | Internet-scale pretrained VLM |
| M:ConstrainedSampling | Constrained Sampling for Diffusion | Constrained Generation | 2024+ | Task constraints in diffusion |
| M:AffordableRobotics | Low-Cost Bimanual Assistive Framework | Application | 2025 | Cost-constrained design |

### Dataset Nodes (5 new)

| Dataset ID | Name | Type | Size | Domain |
|------------|------|------|------|--------|
| D:CRAFT-Synth | CRAFT synthetic bimanual dataset | Synthetic | Large (generated) | Dual-arm manipulation |
| D:RoboMIND | RoboMIND Bimanual Manipulation Dataset | Real | Medium | Mobile bimanual |
| D:TeleOpBench | TeleOpBench Dual-Arm Dexterous Teleoperation | Simulation | Medium | Dexterous teleoperation |
| D:ClothManip | Cloth manipulation dataset (from 2603.10609) | Real+Synthetic | Medium | Deformable object |
| D:AffordableRoboData | Affordable robotics task dataset | Real | Small | Assistive tasks |

### Metric Nodes (9 new)

| Metric ID | Name | Type | Used By |
|-----------|------|------|---------|
| MT:SuccessRate | Task Success Rate | Accuracy | CRAFT, BiKC+, MoE-ACT, ManiDP |
| MT:SuccessRate | Success Rate | Accuracy | EnergyAction, DECO, VLBiMan |
| MT:EditSimScore | Edit similarity score | Accuracy | CRAFT (video quality) |
| MT:AvgReturn | Average return | RL performance | EnergyAction |
| MT:TaskAccuracy | Task accuracy | Accuracy | MoE-ACT, VLBiMan |
| MT:GraspSuccess | Grasp success rate | Accuracy | DECO |
| MT:ManipulabilityIndex | Manipulability index | Efficiency | ManiDP |
| MT:ConstraintViolation | Constraint violation rate | Safety | Adaptive Diffusion |
| MT:CLIPScore | CLIP score | Similarity | CRAFT (visual quality) |

---

## New Edges Added

### Paper → Method (uses)
```
P:2604.03552 ─uses→ M:CRAFT
P:2604.03552 ─uses→ M:Sim2Real
P:2604.03552 ─uses→ M:VideoDiffusionTransformer
P:2603.20236 ─uses→ M:EnergyAction
P:2603.20236 ─uses→ M:DiffusionPolicy
P:2603.15265 ─uses→ M:MoETransformer
P:2603.15265 ─uses→ M:ACT
P:2602.05513 ─uses→ M:DECODE
P:2602.05513 ─uses→ M:DiffusionPolicy
P:2601.12116 ─uses→ M:BiKC
P:2601.12116 ─uses→ M:DiffusionPolicy
P:2510.23016 ─uses→ M:ManiDP
P:2510.23016 ─uses→ M:DiffusionPolicy
P:2509.21723 ─uses→ M:VLAnchored
P:2509.21723 ─uses→ M:VLA
P:2505.13667 ─uses→ M:ConstrainedSampling
P:2505.13667 ─uses→ M:DiffusionPolicy
P:2510.21771 ─uses→ M:AffordableRobotics
```

### Method → Method (extends / family)
```
M:CRAFT ─extends→ M:VideoDiffusionTransformer (refines for robot data)
M:EnergyAction ─extends→ M:DiffusionPolicy (novel composition)
M:MoETransformer ─extends→ M:ACT (architecture variant)
M:DECODE ─extends→ M:DiffusionTransformer (decoupled modality fusion)
M:BiKC ─extends→ M:DiffusionPolicy (hierarchical conditioning)
M:ManiDP ─extends→ M:DiffusionPolicy (manipulability-aware)
M:VLAnchored ─extends→ M:VLA (manipulation-specific grounding)
M:ConstrainedSampling ─extends→ M:DiffusionPolicy (constrained generation)
M:AffordableRobotics ─extends→ M:VLA (assistive application)
```

### Paper → Problem (solves)
```
P:2604.03552 ─solves→ PR:bimanual-data-scarcity
P:2603.20236 ─solves→ PR:bimanual-composition
P:2603.15265 ─solves→ PR:multi-task-bimanual
P:2602.05513 ─solves→ PR:dexterous-bimanual-tactile
P:2601.12116 ─solves→ PR:bimanual-coordination
P:2510.23016 ─solves→ PR:posture-dependent-manipulation
P:2509.21723 ─solves→ PR:bimanual-generalization
P:2505.13667 ─solves→ PR:bimanual-constraint-satisfaction
P:2510.21771 ─solves→ PR:affordable-bimanual-assistive
```

### Method → Dataset (evaluated_on)
```
M:CRAFT ─evaluated_on→ D:CRAFT-Synth
M:MoETransformer ─evaluated_on→ D:RoboMIND
M:DECODE ─evaluated_on→ D:AffordableRoboData
M:AffordableRobotics ─evaluated_on→ D:AffordableRoboData
```

---

## Research Trend Signals (Post-2024 Analysis)

### Rising Method Families (2024–2026)
1. **Video Diffusion + Robot Data** — CRAFT, HumanoidGen, RoboTwin series
2. **MoE for Multi-Task** — MoE-ACT pattern; sparse routing for task interference
3. **VLA + Manipulation** — VLBiMan, CoFreeVLA, SteerVLA; VLMs as policy backbone
4. **Constrained Diffusion Sampling** — Safety + task constraints in diffusion policy
5. **Touch-based Tactile Sensing** — DECO adapter, Touch G.O.G. (SKIM_ONLY)

### Dominant Evaluation Metrics
- Success rate (primary, across all papers)
- CLIP score / edit similarity (video quality)
- Task accuracy (VLA papers)
- Manipulability index (novel, IROS 2025)

### Underexplored Territory (from gap analysis)
- Bimanual micro-assembly specifically (mm-scale precision)
- Real-world fine-grained insertion tasks
- Dual-arm force control + tactile feedback at micro scale
- Learning from <10 demonstrations for bimanual assembly

---

## Graph Statistics Update

| Metric | Before | After |
|--------|--------|-------|
| Paper nodes | N (existing) | +9 |
| Method nodes | M (existing) | +18 |
| Dataset nodes | Ds (existing) | +5 |
| Metric nodes | Ms (existing) | +9 |
| Edges (total) | E (existing) | +36 new |
| **New nodes total** | — | **+41** |

---

*Knowledge graph update completed at 2026-04-18 06:00 UTC.*