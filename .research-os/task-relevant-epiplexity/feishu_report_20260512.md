## 🔔 每日论文更新 — 2026-05-12
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

---

### 🆕 新论文（14 篇，去重后确认全新）

#### DEEP_READ（2 篇）⭐

**[1] NoiseGate: Learning Per-Latent Timestep Schedules as Information Gating in World Action Models**
arXiv: 2605.07794 | 2026-05-08 | cs.RO
推荐理由：首次将 per-latent timestep schedule 表征为可学习的信息门控策略——通过调节 latent frame 的噪声水平来调制其对 action token 的 K/V 可靠性贡献。此机制直接对应 TRE 核心：「在固定算力下，模型从轨迹中提取任务相关结构的选择性能力」。来自 WAM（World Action Models）这一最前沿策略学习范式，是今日最具 TRE 概念共鸣的工作。
→ 优先级：1

**[2] Escaping the Diversity Trap in Robotic Manipulation via Anchor-Centric Adaptation (ACA)**
arXiv: 2605.07381 | 2026-05-08 | cs.RO（ICRA 投稿中）
推荐理由：发现 Diversity Trap：最大化数据多样性的启发式策略反而因估计噪声而不 self-defeating。提出 Coverage–Density Trade-off 形式化，将策略误差分解为估计（密度）项和外推（覆盖）项。这直接挑战「数据量=样本效率」的假设，与 TRE 的核心主张高度共鸣（Diversity Trap 可作为 TRE motivation 整合进论文）。
→ 优先级：2

---

#### SKIM_ONLY（12 篇）

| arXiv ID | 标题 | 一句话摘要 |
|---|---|---|
| 2605.07560 | How to utilize failure demo data? | 通过注意力机制中的分布差异度量选择 failure data，与 TRE 数据选择思路共鸣 |
| 2605.07308 | AT-VLA: Adaptive Tactile Injection for VLA | VLA 选择性触觉注入 + 双流解耦实现 0.04s 闭环，架构层面效率优化 |
| 2605.06175 | VLA-GSE: PEFT with Generalized and Specialized Experts | 谱分解初始化专家路由，更新 2.51% 参数达 SOTA，PEFT 而非数据选择 |
| 2605.07306 | BioProVLA-Agent + AugSmolVLA | AugSmolVLA 数据增强策略提升视觉退化场景下 VLA 鲁棒性，与数据效率共鸣 |
| 2605.06247 | CKT-WAM: Context Knowledge Transfer between WAMs | 跨 WAM 知识迁移，1.17% 可训练参数达 86.1% 成功率，蒸馏而非数据选择 |
| 2605.07687 | PhySPRING: Structure-Preserving Model Reduction | 结构保留的 GNN 模型简化，2.3x 加速维持策略执行效果，与 TRE 核心共鸣 |
| 2605.07943 | TAVIS: Benchmark for Active Vision in Imitation Learning | Active vision（policy 控制 gaze）作为信息选择机制，benchmark + GALT 新指标 |
| 2605.04470 | CRAFT: Counterfactual-to-Interactive RL Fine-Tuning | 密集反事实监督 + 交互事件校正突破稀疏奖励，与 TRE 数据效率共鸣 |
| 2605.05126 | ConsisVLA-4D: Spatiotemporal Consistency in VLA | CV-Aligner/CO-Fuser/CS-Thinker 提升时空一致性，2.3x/2.4x 推理加速 |
| 2605.02757 | Seeing Realism from Simulation | sim-to-real 视频增强，π0 在 LIBERO-Plus 提升 5.1%，数据增强而非结构度量 |
| 2605.02037 | VILAS: Low-cost VLA Platform | 低成本硬件上 VLA 部署验证，低算力场景共鸣但核心在硬件 |
| 2605.01948 | Phone2Act: Low-Cost Teleoperation | 手机遥操作收集 VLA 数据，130 episodes 达 90% 成功率，硬件而非数据选择 |

---

### 竞品对照提醒
- **Level 1（TRE 核心竞品）**：WM-DAgger (2604.11351)、RoVer (2510.10975)（来自 2026-05-11）；ADO (2410.11820)、Self-Play Learnable Info Gain (2603.02218)（已知基础工作）
- 今日新论文未落入 Level 1 范围

### Epiplexity 追踪
仍未发现 epiplexity × robot learning 的直接 follow-up。NoiseGate (2605.07794) 在概念层面最接近 TRE，但并非显式基于 Epiplexity 框架。Epiplexity (2601.03220, 2026-01) 发布 4 个月，机器人领域 follow-up 仍为空白——这是 TRE 的差异化机会。

### 关键发现
1. **NoiseGate 是今日最重要发现**：信息门控作为可学习策略，与 TRE 核心机制高度共鸣
2. **Diversity Trap 发现**：直接挑战数据量假设，可作为 TRE 论文 motivation 的核心证据
3. **WAM 领域活跃**：NoiseGate、CKT-WAM、PhySPRING 均来自 WAM 方向，是 TRE 最相关的策略学习范式
4. **VLA 效率方法持续丰富**：AT-VLA、VLA-GSE、AugSmolVLA、ConsisVLA-4D 等从架构层面提供了 TRE 的互补视角

---
明日优先级：Deep Read NoiseGate + ACA，提取可整合进 TRE 论文的核心洞察。