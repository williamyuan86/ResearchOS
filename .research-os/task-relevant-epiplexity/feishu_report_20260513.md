## 🔔 每日论文更新 — 2026-05-13
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

---

### 🆕 新论文（8 篇，去重后确认全新）

#### DEEP_READ（2 篇）⭐

**[1] GuidedVLA: Specifying Task-Relevant Factors via Plug-and-Play Action Attention Specialization**
arXiv: 2605.12369 | 2026-05-12 | cs.RO
推荐理由：名称即为「Task-Relevant Factors」——显式学习任务相关特征而非隐式端到端监督，直接对应 TRE 核心概念。GuidedVLA 区分「task-relevant features」与「spurious correlations」（视觉捷径、环境伪影），这与 TRE 的「task-relevant structure vs raw bytes」框架高度共鸣。可作为 TRE 论文 related work 的直接候选，或作为实验对照方法。
→ 优先级：1（命名直接命中 TRE 核心概念）

**[2] Learning What Matters: Adaptive Information-Theoretic Objectives for Robot Exploration (QOED)**
arXiv: 2605.12084 | 2026-05-12 | cs.RO
推荐理由：使用 Fisher 信息矩阵的特征空间分析来识别可观察子空间并选择可识别参数方向，同时抑制干扰效应。这本质上是一个「learnable information」评估和引导系统，与 TRE 的信息论框架互补。QOED 的 identifiable direction selection 可整合进 TRE proxy 设计，作为信息密度的操作化指标。
→ 优先级：2（Fisher 信息矩阵方法可作为 TRE proxy 估计的技术路线参考）

---

#### SKIM_ONLY（5 篇）

| arXiv ID | 标题 | 一句话摘要 |
|---|---|---|
| 2605.12236 | TMRL: Diffusion Timestep-Modulated Pretraining | Diffusion timestep 调制解决 BC 预训练窄分布瓶颈，与 NoiseGate timestep gating 方法论共鸣 |
| 2605.12162 | X-Imitator: Bidirectional Action-Pose Interaction | 双向动作-姿态交互的空间感知模仿学习，与 TRE 有弱共鸣但核心在感知-动作耦合 |
| 2605.12167 | MoLatAct: Mixture of Latent Actions | 视频生成 + latent action mixture，用于 bridging video 和 action execution |
| 2605.12228 | Morphologically Equivariant Flow Matching | 形态对称性作为双腕移动操作的归纳偏置，与 TRE 主题关联较弱 |
| 2605.12247 | SI-Diff: Force-Domain Diffusion for Insertion | 力域扩散策略用于接触丰富装配，领域特定而非 TRE 核心方向 |

---

#### REJECT（1 篇）

- **SafeManip (2605.12386)** — 时序安全评估基准，与样本效率无关

---

### 竞品对照提醒
- **Level 1（TRE 核心竞品）**：NoiseGate (2605.07794)、ACA (2605.07381)（来自 2026-05-12）；ADO (2410.11820)、Self-Play Learnable Info Gain (2603.02218)（已知基础工作）
- 今日 GuidedVLA 和 QOED 未落入 Level 1 范围，但提供了 TRE 框架的命名共鸣（GuidedVLA）和方法论互补（QOED）

### Epiplexity 追踪
仍未发现 epiplexity × robot learning 的直接 follow-up。QOED (2605.12084) 使用 Fisher 信息矩阵做 learnable information objectives，与 TRE 信息论框架互补但非显式基于 Epiplexity。GuidedVLA (2605.12369) 的「Task-Relevant Factors」命名直接命中 TRE 核心概念。Epiplexity (2601.03220, 2026-01) 发布 4 个月，机器人领域 follow-up 仍为空白——这是 TRE 的差异化机会。

### 关键发现
1. **GuidedVLA 是今日最重要发现**：命名直接包含「Task-Relevant Factors」，显式建模任务相关特征 vs 伪相关，是 TRE 核心概念的直接共鸣
2. **QOED 提供 Fisher 信息矩阵路线**：可作为 TRE proxy 估计的技术参考，identifiable direction selection 与 TRE 信息密度操作化思路共鸣
3. **QOED 与 GuidedVLA 的互补性**：两者都关注「模型应该学什么」而非「模型应该有多少数据」，构成 TRE 框架的理论支撑和方法论参照
4. **累积图谱更新**：KG 新增 4 节点 + 8 边，现共计 19 节点 / 20 边

---
明日优先级：Deep Read GuidedVLA + QOED，提取 Fisher 信息矩阵方法与 task-relevant attention 机制作为 TRE 论文方法论基础。