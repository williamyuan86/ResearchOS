# 每日论文更新 — 2026-05-14
项目：language-induced-structural-intervention-policy

## 研究背景

语言诱导的结构干预策略（LSIP）：让 step-level 语言在 policy 内部充当结构控制变量，生成可执行的 LanguageCausalGraph，对 object-token attention 拓扑、edge-level communication mask、以及 step-level mechanism 进行明确干预。

核心对标：
- Level 1：CIVIL / AutoFocus-IL / OREO / CAGE / GuidedVLA
- 问题域：causal confusion / spurious correlation / OOD generalization

---

## 本次发现（3 篇，去重后全新）

### SKIM_ONLY（3 篇）

**1. HCLSM: Hierarchical Causal Latent State Machines for Object-Centric World Modeling**
- arXiv: 2603.29090 | cs.LG | 2026-03-31
- 作者：Jaber Jaber, Osama Jaber (RightNow AI)
- 方法：层级因果潜状态机。核心组件：
  - Slot Attention + Spatial Broadcast Decoding → 物体中心分解
  - 三层时序引擎：SSM（连续物理） + Sparse Transformer（离散事件） + Compressed Transformer（抽象目标）
  - GNN 学习交互模式中的因果结构
  - 双阶段训练：空间重建 → 时序预测
- 问题：object-centric world modeling, causal structure learning
- 与 LSIP 关系：因果世界建模方向与 LanguageCausalGraph 概念相关，但：
  - 无语言作为结构变量
  - 是世界模型组件，非 policy 内部注意力拓扑干预
  - 是 SKIM_ONLY，不是核心方法竞争对手
- must_compare: false

**2. Learning Structured Robot Policies from Vision-Language Models via Synthetic Neuro-Symbolic Supervision**
- arXiv: 2604.02812 | cs.RO | 2026-04
- 作者：Alessandro Adami, Tommaso Tubaldo, Marco Todescato, Ruggero Carli, Pietro Falco
- 方法：VLM 生成 Behavior Tree 策略。神经符号方法，视觉观察 + 语言指令 + 系统规格 → 可执行 BT 策略。合成数据自动监督，真实机器人双臂实验验证。
- 问题：opaque VLA policies, interpretable robot control, synthetic supervision
- 与 LSIP 关系：
  - 语言用于任务规格化（BT 生成），不是内部结构变量
  - 无 LanguageCausalGraph，无 edge-level 语义约束
  - 与 LSIP 的"结构化注意力"路线完全不同
- must_compare: false

**3. LIDEA: Human-to-Robot Imitation Learning via Implicit Feature Distillation and Explicit Geometry Alignment**
- arXiv: 2604.10677 | cs.RO | 2026-04-12
- 作者：Yifu Xu*, Bokai Lin*, Xinyu Zhan, Hongjie Fang, Yong-Lu Li, Cewu Lu, Lixin Yang（上海交大）
- 方法：双阶段转换蒸馏。2D 隐式特征对齐（共享潜在空间）+ 3D 物体无关几何对齐。人视频 → 机器人策略，80% 机器人演示替代，OOD 泛化。
- 问题：embodiment gap, data efficiency, OOD generalization from human videos
- 与 LSIP 关系：
  - 解决 OOD 泛化但通过人体桥接（特征 + 几何对齐）
  - 不涉及 causal confusion in IL
  - 不同问题框架，不是 LSIP 核心路线
- must_compare: false

---

## 竞品对照提醒

Level 1 必须正面对比：
- **GuidedVLA (2605.12369, RSS 2026)** — 最高优先级，本月新发布，手动定义的辅助信号控制注意力头专业化，LSIP 的语言作为结构变量路线形成直接竞争
- **CIVIL (2504.17959)** — 语言→saliency mask，不是结构变量；必须明确区分
- **AutoFocus-IL (2511.18617)** — VLM prompt→saliency，无语言作为结构变量
- **CAGE (2410.14974)** — 因果注意力是时序依赖约束，非语言诱发
- **OREO (2110.14118)** — 随机物体 dropout，无法表达边级语义约束

---

## 统计

- 本次新增：3 篇（0 DEEP_READ, 3 SKIM_ONLY）
- 累计总量：24 篇（3 DEEP_READ, 21 SKIM_ONLY, 0 REJECT）
- DEEP_READ 保持：2605.12369_GuidedVLA, 2507.22380, NeurIPS2019_deHaan

---

## 执行摘要

本次搜索覆盖 30+ 篇候选论文，通过多路 Brave Search + SearXNG + arXiv 直接抓取组合验证。发现 3 篇新论文均属 SKIM_ONLY 级别，原因是：
- HCLSM：因果世界建模，无语言作为结构变量
- Structured VLA：语言作为任务规格输出，非 policy 内部结构控制
- LIDEA：解决身形桥接问题，非 causal confusion 干预路线

当前 LSIP 的核心竞争威胁仍然是 **GuidedVLA（RSS 2026）**，需要重点跟进。