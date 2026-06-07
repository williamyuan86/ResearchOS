## 🔔 每日论文更新 — 2026-05-27
**项目：** task-relevant-epiplexity

---

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

---

### 🆕 新论文（5 篇，去重后确认全新）

**DEEP_READ（2 篇）**

**① FineVLA — Fine-Grained Instruction Alignment for Steerable Vision-Language-Action Policies**
- **arXiv:** 2605.27284 | **年份:** 2026 | **Venue:** arXiv cs.RO
- **推荐理由：** FineVLA-Data 构建 972K 轨迹的细粒度注释密度 pipeline，发现 FG:Raw 配比呈 inverted-U 曲线（峰值 1:2~1:1），直接验证"数据中 task-relevant 结构密度决定样本效率"——与 TRE 核心假设高度共鸣；VLM 注释器本质是 task-relevant 信息自动提取的代理工具。

**② TPS-Drive — Task-Guided Representation Purification for VLM-based Autonomous Driving**
- **arXiv:** 2605.27038 | **年份:** 2026 | **Venue:** arXiv cs.RO
- **推荐理由：** Agent-Centric Tokenizer 在固定 codebook budget 下将容量从静态背景重分配到关键动态物体，本质是"在有限 FLOPs 下最大化 task-relevant token 压缩"——与 TRE 的计算受限数据选择原则直接一致；NAVSIMv1/v2 SOTA 提供效率基线参考。

**SKIM_ONLY（3 篇）**

- **KIL (2605.26649)** — Keypoint Imitation Learning，75% vs RGB 47%，keypoints 作为数据高效中间表征，与 TRE 的中间表征价值假设弱共鸣；IROS 2026 投稿
- **HyperSim (2605.26638)** — Adversarial trajectory generation 扩大数据多样性，sim-to-real 80%/95% 成功率，与 ADO 数据多样性优化方向重叠
- **ContinualVLA (2605.26820)** — 首个 real-world continual VLA 研究，发现 catastrophic forgetting，提示新任务数据质量比体量更重要

---

### 竞品对照提醒
**Level 1 竞品：** CIVIL / AutoFocus-IL / OREO / CAGE（LSIP 项目）；ADO / Self-Play Learnable Information Gain（TRE 项目）

本次 2 篇 DEEP_READ 均不直接属于上述类，但：
- FineVLA 的 inverted-U 曲线为 TRE 的"最优配比"提供了独立实证支撑
- TPS-Drive 的 Agent-Centric Tokenizer 与 TRE 的固定 FLOPs/budget 下最大化 task-relevant 结构原则高度共鸣

**Epiplexity 直接 follow-up：** 仍未发现。

---

### 本次流程摘要
- **搜索范围：** cs.RO recent listing（Wed May 27 + Tue May 26 共 ~129 篇）
- **候选总数：** ~129 篇 → 去重过滤 → **5 篇真正全新**
- **分类：** DEEP_READ 2 / SKIM_ONLY 3 / REJECT 15
- **Graph 更新：** +5 论文节点，+5 关系边（55 nodes / 56 edges）
- **Pipeline State：** 已更新