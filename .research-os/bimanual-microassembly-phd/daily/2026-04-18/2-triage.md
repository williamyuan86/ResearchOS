# Triage Report — 2026-04-18
## Project: bimanual-microassembly-phd
## Pipeline Stage: 1.2 (Paper Triage)

---

## Triage Criteria

| Verdict | Definition |
|---------|------------|
| **REJECT** | 明显不相关；问题不值得关注；方法与双臂微操作无关 |
| **SKIM_ONLY** | 相关但非高度聚焦；无需深度分析；有参考价值但不可直接复用 |
| **DEEP_READ** | 与双臂微操作或机器人学习高度相关；方法/数据/指标有直接参考价值 |

---

## Triage Results

### Tier 1: DEEP_READ — 核心相关（直接参考价值）

| # | arXiv ID | Title | Verdict | Key Reason |
|---|----------|-------|---------|------------|
| 1 | 2604.03552 | CRAFT: Video Diffusion for Bimanual Robot Data Generation | **DEEP_READ** | 直接解决双臂演示数据稀缺的核问题；Sim2Real框架与微操作数据增强高度相关；视频扩散生成+动作标签同步是可用方案 |
| 2 | 2603.20236 | EnergyAction: Unimanual to Bimanual Composition with Energy-Based Models | **DEEP_READ** | 将单臂操作策略组合为双臂动作；能量模型驱动双臂协调；与微操作双臂协调策略直接相关 |
| 3 | 2603.15265 | MoE-ACT: Scaling Multi-Task Bimanual Manipulation with Sparse MoE Transformers | **DEEP_READ** | 多任务双臂操作统一策略；稀疏MoE解决任务干扰；与通用双臂操作策略直接相关 |
| 4 | 2602.05513 | DECO: Decoupled Multimodal Diffusion Transformer for Bimanual Dexterous Manipulation with Plugin Tactile Adapter | **DEEP_READ** | 灵巧双手双臂操作；触觉适配器；Diffusion Transformer；与精细操作高度相关 |
| 5 | 2601.12116 | BiKC+: Bimanual Hierarchical Imitation with Keypose-Conditioned Coordination-Aware Policies | **DEEP_READ** | 双臂分层模仿学习；关键姿态条件；协调一致性；直接对标双臂微操作技能学习 |
| 6 | 2510.23016 | ManiDP: Manipulability-Aware Diffusion Policy for Posture-Dependent Bimanual Manipulation | **DEEP_READ** | 可操作性感知扩散策略；姿态依赖的双臂操控；扩散模型+双臂操作；与微操作策略直接相关 |
| 7 | 2509.21723 | VLBiMan: Vision-Language Anchored One-Shot Demo Enables Generalizable Bimanual Manipulation | **DEEP_READ** | VL导向的单样本双臂泛化；VLBiMan在ICLR 2026；泛化能力与微操作技能迁移直接相关 |
| 8 | 2505.13667 | Adaptive Diffusion Constrained Sampling for Bimanual Robot Manipulation | **DEEP_READ** | 约束扩散采样用于双臂操作；被ICRA 2026接收；扩散模型+双臂轨迹优化直接相关 |
| 9 | 2510.21771 | Improving the Performance of AI-powered Affordable Robotics for Assistive Tasks (CoRL 2025) | **DEEP_READ** | 低成本双臂辅助机器人；AFFORDABLE ROBOTICS直接针对辅助操作；CoRL 2025认可 |

### Tier 2: SKIM_ONLY — 相关但非核心

| # | arXiv ID | Title | Verdict | Key Reason |
|---|----------|-------|---------|------------|
| 10 | 2603.10609 | Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm | **SKIM_ONLY** | 单臂实现类双臂操作；触觉感知+布操作有参考价值；但非真实双臂系统，相关性中等 |
| 11 | 2603.08541 | EquiBim: Learning Symmetry-Equivariant Policy for Bimanual Manipulation | **SKIM_ONLY** | 对称等变策略；新颖性好，但等变性对微操作的价值有限；作为对称性方法有参考 |
| 12 | 2603.07663 | DAISS: Phase-Aware Imitation Learning for Dual-Arm Robotic Ultrasound-Guided Interventions | **SKIM_ONLY** | 医疗双臂超声引导；模仿学习+阶段感知；领域专用，非通用微操作 |
| 13 | 2601.21712 | CoFreeVLA: Collision-Free Dual-Arm Manipulation via VLA + Risk Estimation | **SKIM_ONLY** | VLA+碰撞避免；双臂安全操控；VLA方向有参考价值；但主要解决安全问题而非精细操作 |
| 14 | 2601.01651 | DemoBot: Efficient Learning of Bimanual Manipulation with Dexterous Hands From Third-Person Human Videos | **SKIM_ONLY** | 从人类视频学习灵巧双手双臂；从第三人称视频蒸馏；新视角，相关但非微操作核心 |
| 15 | 2512.24653 | RoboMIND 2.0: A Multimodal, Bimanual Mobile Manipulation Dataset | **SKIM_ONLY** | 双臂移动操作数据集；数据建树有价值；但非微操作专用，数据集规模参考 |
| 16 | 2512.09297 | One-Shot Real-World Demonstration Synthesis for Scalable Bimanual Manipulation | **SKIM_ONLY** | 单样本真实演示合成；数据合成方法有参考；但双臂+泛化，非微操作聚焦 |
| 17 | 2511.21264 | Sampling-Based Optimization with Parallelized Physics Simulator for Bimanual Manipulation | **SKIM_ONLY** | 基于采样的优化+并行物理仿真；双臂轨迹优化方法参考；仿真优化思路有参考价值 |
| 18 | 2508.18268 | SafeBimanual: Diffusion-based Trajectory Optimization for Safe Bimanual Manipulation | **SKIM_ONLY** | 扩散轨迹优化+安全约束；安全操控而非精细微操作；方法论有参考价值 |
| 19 | 2508.11002 | 3D FlowMatch Actor: Unified 3D Policy for Single- and Dual-Arm Manipulation | **SKIM_ONLY** | 统一单臂/双臂3D策略；流匹配方法；通用框架，非微操作专用 |
| 20 | 2509.21256 | BiNoMaP: Learning Category-Level Bimanual Non-Prehensile Manipulation Primitives | **SKIM_ONLY** | 双臂非抓取操作基元；类别级非预抓取操作；方法新但非精细操作核心 |
| 21 | 2508.05342 | Information-Theoretic Graph Fusion with VLA for Policy Reasoning and Dual Robotic Control | **SKIM_ONLY** | 信息论图融合+VLA；政策推理+双臂控制；VLA方法有参考价值 |
| 22 | 2507.00833 | HumanoidGen: Data Generation for Bimanual Dexterous Manipulation via LLM Reasoning | **SKIM_ONLY** | LLM推理生成灵巧双手数据；人形+双臂数据生成；数据生成思路有参考 |
| 23 | 2506.23351 | RoboTwin Dual-Arm Collaboration Challenge at CVPR 2025 | **SKIM_ONLY** | 双臂协作挑战赛；CVPR 2025 benchmark；基准测试参考价值，非方法论文 |
| 24 | 2506.19842 | ManiGaussian++: General Robotic Bimanual Manipulation with Hierarchical Gaussian World Model | **SKIM_ONLY** | 高斯世界模型+双臂操作；层次化生成模型；方法有参考价值但非微操作核心 |
| 25 | 2506.18088 | RoboTwin 2.0: Scalable Data Generator + Benchmark with Domain Randomization | **SKIM_ONLY** | RoboTwin 2.0数据生成+基准；仿真数据+域随机化；数据生成参考 |
| 26 | 2506.13428 | VLM-SFD: VLM-Assisted Siamese Flow Diffusion for Dual-Arm Cooperative Manipulation | **SKIM_ONLY** | VLA+流扩散+双臂协作；IEEE RA-L；VLA方法参考但非微操作核心 |
| 27 | 2505.24156 | Towards a Generalizable Bimanual Foundation Policy via Flow-based Video Prediction | **SKIM_ONLY** | 流预测基础策略；泛化双臂策略；方法论有参考但非微操作专用 |
| 28 | 2505.12748 | TeleOpBench: Simulator-Centric Benchmark for Dual-Arm Dexterous Teleoperation | **SKIM_ONLY** | 遥操作基准；仿真中心基准；benchmark参考价值，非方法论文 |

### Tier 3: REJECT — 不相关

| # | arXiv ID | Title | Verdict | Key Reason |
|---|----------|-------|---------|------------|
| 29 | 2509.07957 | Graph-Fused VLA for Policy Reasoning in Multi-Arm Robotic Manipulation | **REJECT** | 多臂机械臂操控（非人形双臂）；语义策略推理；与微操作关联弱 |
| 30 | 2603.03596 | MEM: Multi-Scale Embodied Memory for Vision Language Action Models | **REJECT** | VLA记忆机制；通用视觉-语言-动作模型；非双臂专用，无直接微操作价值 |
| 31 | 2601.00675 | RoboReward: General-Purpose Vision-Language Reward Models for Robotics | **REJECT** | 通用视觉-语言奖励模型；非双臂专用；奖励建模方向，非微操作研究 |

---

## Triage Summary

| Category | Count |
|----------|-------|
| DEEP_READ | 9 |
| SKIM_ONLY | 19 |
| REJECT | 3 |
| **Total** | **31** |

---

## DEEP_READ Papers — Action Items

1. **2604.03552 (CRAFT)** — 视频扩散生成双臂数据；Sim2Real框架；待深度分析
2. **2603.20236 (EnergyAction)** — 能量模型组合双臂动作；待深度分析
3. **2603.15265 (MoE-ACT)** — 稀疏MoE多任务双臂；待深度分析
4. **2602.05513 (DECO)** — 灵巧双手触觉+扩散Transformer；待深度分析
5. **2601.12116 (BiKC+)** — 双臂分层关键姿态策略；IEEE TASE接收；待深度分析
6. **2510.23016 (ManiDP)** — 可操作性感知扩散策略；IROS 2025；待深度分析
7. **2509.21723 (VLBiMan)** — ICLR 2026，VL导向泛化；待深度分析
8. **2505.13667 (Adaptive Diffusion Constrained Sampling)** — ICRA 2026；待深度分析
9. **2510.21771 (Affordable Robotics)** — CoRL 2025；待深度分析

---

*Triage completed at 2026-04-18 06:00 UTC. Source: local_llm (direct arXiv abstract analysis).*