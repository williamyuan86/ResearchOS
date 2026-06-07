# Paper Discovery + Triage Report
**Date:** 2026-04-16
**Project:** bimanual-microassembly-phd
**Search Run ID:** search_20260416_a1b2c3d4

---

## Discovery Summary

### 来源分布
| 搜索线 | 数量 | 备注 |
|--------|------|------|
| 路径一：arXiv顶会关键词搜索 | 7篇 | dual-arm robot manipulation precision assembly |
| 路径二：Sergey Levine author tracking | ~50篇 | 最近6个月新工作 |
| 路径三：Chelsea Finn author tracking | ~20篇 | 同期工作 |
| Hacker News热帖 | 1篇 | Gemini Robotics-ER 1.6 (198pts) |

**总计候选：~78篇**（去重后约55篇唯一论文）

---

## Paper Triage Verdicts

### 🔴 DEEP_READ — 直接高度相关（需深度分析）

| # | Paper | arXiv ID | Venue | Triage理由 |
|---|-------|----------|-------|-----------|
| 1 | **DemoBot: Efficient Learning of Bimanual Manipulation with Dexterous Hands From Third-Person Human Videos** | 2601.01651 | arXiv cs.RO (Jan 2026) | **最直接相关**：双臂灵巧手manipulation，从第三人称视频学习，bimanual核心主题 |
| 2 | **A3D: Adaptive Affordance Assembly with Dual-Arm Manipulation** | 2601.11076 | AAAI 2026 Oral | **直接相关**：dual-arm manipulation for furniture assembly，顶会认可，affordance概念对microassembly有直接启发 |
| 3 | **FILIC: Dual-Loop Force-Guided Imitation Learning with Impedance Torque Control for Contact-Rich Manipulation Tasks** | 2509.17053 | arXiv cs.RO (Sep 2025) | **直接相关**：force-guided IL + impedance control，contact-rich manipulation，精密操作核心技能 |

### 🟡 SKIM_ONLY — 间接相关（快速浏览）

| # | Paper | arXiv ID | Venue | Triage理由 |
|---|-------|----------|-------|-----------|
| 4 | RoCo Challenge at AAAI 2026: Benchmarking Robotic Collaborative Manipulation for Assembly Towards Industrial Automation | 2603.15469 | AAAI 2026 | 相关：协作manipulation assembly benchmark，但方向偏工业而非microassembly |
| 5 | MEM: Multi-Scale Embodied Memory for Vision Language Action Models | 2603.03596 | arXiv cs.RO (Mar 2026) | 相关：VLA memory机制，长期任务规划对microassembly有参考价值 |
| 6 | Learning Affordances at Inference-Time for Vision-Language-Action Models | 2510.19752 | arXiv cs.RO (Oct 2025) | 相关：affordance inference，可用于microassembly任务状态判断 |
| 7 | ByteWrist: A Parallel Robotic Wrist Enabling Flexible Anthropomorphic Motion for Confined Spaces | 2509.18084 | arXiv cs.RO (Sep 2025) | 硬件设计：狭小空间运动学设计，microassembly场景可能涉及 |
| 8 | Robust Finetuning of Vision-Language-Action Robot Policies via Parameter Merging | 2512.08333 | ICLR 2026 | 方法：VLA finetuning，parameter merging对后续微调有参考 |
| 9 | π^*_{0.6}: a VLA That Learns From Experience | 2511.14759 | Physical Intelligence (Nov 2025) | 方法：VLA + RL from experience，generalist policy学习范式 |
| 10 | Human to Robot Transfer in Vision-Language-Action Models | 2512.22414 | arXiv cs.RO (Dec 2025) | 方法：human video → robot policy，视频模仿学习对数据采集有参考 |
| 11 | RoboReward: General-Purpose Vision-Language Reward Models for Robotics | 2601.00675 | arXiv cs.RO (Jan 2026) | 相关：VLM reward model，对microassembly中success detection有参考 |
| 12 | OmniVLA: An Omni-Modal Vision-Language-Action Model for Robot Navigation | 2509.19480 | arXiv cs.RO (Sep 2025) | 多模态goal specification，学习范式有参考价值 |
| 13 | AsyncVLA: An Asynchronous VLA for Fast and Robust Navigation on the Edge | 2602.13476 | arXiv cs.RO (Feb 2026) | 推理效率：async control框架，real-time控制优化思路 |
| 14 | Real-Time Execution of Action Chunking Flow Policies | 2506.07339 | NeurIPS 2025 | action chunking + real-time执行，VLA推理延迟优化 |
| 15 | Steerable Vision-Language-Action Policies for Embodied Reasoning and Hierarchical Control | 2602.13193 | arXiv cs.RO (Feb 2026) | hierarchical control + VLA，精密操作的分层控制有参考 |
| 16 | SteerVLA: Steering Vision-Language-Action Models in Long-Tail Driving Scenarios | 2602.08440 | arXiv cs.RO (Feb 2026) | VLA steering，场景泛化思路 |
| 17 | CAST: Counterfactual Labels Improve Instruction Following in Vision-Language-Action Models | 2508.13446 | arXiv cs.RO (Aug 2025) | instruction following，数据多样性提升方法 |
| 18 | PolaRiS: Scalable Real-to-Sim Evaluations for Generalist Robot Policies | 2512.16881 | arXiv cs.RO (Dec 2025) | sim-to-real evaluation，benchmark设计参考 |
| 19 | Training-Time Action Conditioning for Efficient Real-Time Chunking | 2512.05964 | arXiv cs.RO (Dec 2025) | action chunking训练时优化，推理效率提升 |
| 20 | DA-VIL: Adaptive Dual-Arm Manipulation with RL and Variable Impedance Control | 2410.19712 | arXiv cs.RO (Oct 2024) | 双臂manipulation + variable impedance，直接方法论参考 |

### ⚫ REJECT — 不相关

| # | Paper | Triage理由 |
|---|-------|-----------|
| R1 | Bridging the Simulation-to-Experiment Gap with Generative Models | 材料科学方向，与robot manipulation无关 |
| R2 | Offline Materials Optimization with CliqueFlowmer | 计算材料发现，无机器人内容 |
| R3 | Q-learning with Adjoint Matching | diffusion policy优化，但无manipulation实验 |
| R4 | Decoupled Q-Chunking | 通用RL理论，无robotics应用 |
| R5 | Natural Language Actor-Critic | LLM agent方向，robotics无关 |
| R6 | Zero-Overhead Introspection for Adaptive Test-Time Compute | LLM introspection，robotics无关 |
| R7 | Intention-Conditioned Flow Occupancy Models | 通用RL foundation model，无robotics |
| R8 | Multistep Quasimetric Learning for Scalable GCRL | Goal-conditioned RL理论 |
| R9 | Transitive RL: Value Learning via Divide and Conquer | GCRL理论 |
| R10 | Dual Goal Representations | GCRL理论 |
| R11 | Offline Goal-conditioned RL with Quasimetric Representations | GCRL理论 |
| R12 | Horizon Reduction Makes RL Scalable | 通用RL scalability |
| R13 | Behavioral Exploration: Learning to Explore via In-Context Adaptation | 通用exploration |
| R14 | Compute-Optimal Scaling for Value-Based Deep RL | RL scaling理论 |
| R15 | Visual Pre-Training on Unlabeled Images using RL | 视觉预训练，robotics无关 |
| R16 | What Really Matters in Matrix-Whitening Optimizers? | 优化器理论 |
| R17 | A Stable Whitening Optimizer for Efficient Neural Network Training | 优化器理论 |
| R18 | Diffusion Guidance Is a Controllable Policy Improvement Operator | diffusion理论，虽有Abbeel参与但无manipulation |
| R19 | RLAC: Reinforcement Learning with Adversarial Critic | LLM generation，robotics无关 |
| R20 | Consistently Simulating Human Personas with Multi-Turn RL | persona simulation，robotics无关 |
| R21 | Evaluating & Reducing Deceptive Dialogue from LLMs | LLM safety，robotics无关 |
| R22 | Training LLM Agents to Empower Humans | LLM agent，robotics无关 |
| R23 | Self-Challenging Language Model Agents | LLM agent，robotics无关 |
| R24 | Planning without Search: Refining Frontier LLMs | LLM planning |
| R25 | Learning to Reason without External Rewards | LLM reasoning |
| R26 | Learning to Drive Anywhere with Model-Based Reannotation | 驾驶导航，无microassembly |
| R27 | RoboArena: Distributed Real-World Evaluation of Generalist Robot Policies | benchmark泛化评估 |
| R28 | Steering Your Diffusion Policy with Latent Space RL | diffusion policy RL，无robotics实验 |
| R29 | Posterior Behavioral Cloning | BC + RL finetuning，方法论相关但无manipulation |
| R30 | Training Strategies for Efficient Embodied Reasoning | VLA reasoning效率 |
| R31 | Knowledge Insulating VLAs: Train Fast, Run Fast, Generalize Better | VLA efficiency |
| R32 | π_{0.5}: a VLA with Open-World Generalization | VLA generalist |
| R33 | AutoEval: Autonomous Evaluation of Generalist Robot Manipulation Policies | policy评估，无直接方法 |
| R34 | Scalable Offline Model-Based RL with Action Chunks | offline MBRL理论 |
| R35 | Leveraging Discrete Function Decomposability for Scientific Design | 科学设计，无robotics |
| R36 | Emergence of Human to Robot Transfer in VLAs | 已在SKIM |
| R37 | Learning Affordances at Inference-Time | 已在SKIM |

### 🟢 HN Paper — Gemini Robotics-ER 1.6

| Source | Title | Relevance | Triage |
|--------|-------|-----------|--------|
| Hacker News (198pts) | Gemini Robotics-ER 1.6: Powering real-world robotics tasks through enhanced embodied reasoning | 泛化robotic manipulation | SKIM_ONLY（embodied reasoning, pointing, success detection，精密操作可参考但非microassembly核心） |

---

## DEEP_READ 论文详情

### D1: DemoBot (2601.01651)
- **Title**: DemoBot: Efficient Learning of Bimanual Manipulation with Dexterous Hands From Third-Person Human Videos
- **Authors**: Yucheng Xu, Xiaofeng Mao, Elle Miller, Xinyu Yi, Yang Li, Zhibin Li, Robert B. Fisher
- **Venue**: arXiv cs.RO, Jan 2026
- **Core**: 从第三人称人类视频学习双臂灵巧手manipulation，efficient learning framework
- **Relevance**: 核心主题完全对齐，双臂+灵巧手+视频模仿学习
- **Code**: 未发现

### D2: A3D (2601.11076)
- **Title**: A3D: Adaptive Affordance Assembly with Dual-Arm Manipulation
- **Authors**: Jiaqi Liang, Yue Chen, Qize Yu, Yan Shen, Haipeng Zhang, Hao Dong, Ruihai Wu
- **Venue**: AAAI 2026 Oral, Jan 2026
- **Core**: 自适应affordance assembly using dual-arm manipulation, furniture assembly
- **Relevance**: 直接的双臂manipulation assembly任务，affordance概念对microassembly高度相关
- **Code**: 未发现

### D3: FILIC (2509.17053)
- **Title**: FILIC: Dual-Loop Force-Guided Imitation Learning with Impedance Torque Control for Contact-Rich Manipulation Tasks
- **Authors**: Haizhou Ge, Yufei Jia, Zheng Li, Yue Li, Zhixing Chen, Ruqi Huang, Guyue Zhou
- **Venue**: arXiv cs.RO, Sep 2025
- **Core**: 双环force-guided IL + impedance torque control, contact-rich manipulation
- **Relevance**: 精密操作的核心force/contact控制，对microassembly直接相关
- **Code**: 未发现

---

## 统计

- **DEEP_READ**: 3篇
- **SKIM_ONLY**: 20篇  
- **REJECT**: 37篇
- **Total candidates**: 55篇（去重后）
- **Source breakdown**: arXiv关键词(7) + Levine追踪(~28) + Finn追踪(~19) + HN(1)
