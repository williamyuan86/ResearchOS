## 🔔 每日论文更新 — 2026-05-22
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/低数据/强 OOD 的机器人策略学习中，比数据量本身更能解释成功率与样本效率」。

### 🆕 新论文（3 篇 DEEP_READ，去重后确认全新）

#### DEEP_READ #1｜2502.08623｜Robot Data Curation with Mutual Information Estimators
- **年份：** 2025-02
- **一句话推荐理由：** ★★★★★ **今日最重要发现。** 直接使用 **互信息（MI）** 来量化机器人演示数据的质量——通过估计状态与动作之间的 MI 来衡量每条轨迹的「动作多样性与可预测性」，这是 TRE proxy 最直接的现有实现。
- **方法：** 基于 kNN 互信息估计 + VAE 嵌入状态和动作。计算每条轨迹对整体状态-动作 MI 的平均贡献，作为数据质量的代理指标。支持将演示数据集按专家评分划分为高质量/低质量。
- **关键结果：** RoboMimic 上按 MI 过滤后数据训练的策略提升 5-10%；在真实 ALOHA 和 Franka 设置中表现更好。
- **与 TRE 的关联：** 
  - 这是目前最接近 TRE proxy 的现成工作——用信息论度量直接衡量轨迹的数据质量，而非依赖数据量
  - 区别在于：他们的 MI 度量是非条件/任务无关的（状态-动作 MI），TRE 需要的是「给定任务目标下的条件互信息」
  - 可直接作为 baseline 对照：我们的 TRE proxy 应证明在 task-conditioned 设定下比无条件 MI 能更好地解释成功率

#### DEEP_READ #2｜2509.24797｜Fidelity-Aware Data Composition for Robust Robot Generalization (CIFT)
- **年份：** 2025-09
- **一句话推荐理由：** 提出 **信息保真度**（Information Fidelity）作为数据组成的代理，通过特征空间几何识别 **去相干点**（Decoherence Point）——一个训练稳定性退化的相变边界。与 TRE 的「数据质量相变」概念高度一致。
- **方法：** CIFT 框架：将数据组成建模为优化问题 + Multi-View Video Augmentation (MVAug) 生成因果解缠的数据谱。在 π0 和 Diffusion Policy 上验证。
- **关键结果：** OOD 成功率提升超过 54%；信息保真度代理在相变点前有效预测训练稳定性
- **与 TRE 的关联：**
  - 信息保真度 ≈ TRE proxy 的另一种代理形式（通过特征几何而非信息论）
  - 「识别相变点」的概念与 TRE 的「等 FLOPs 下数据质量拐点」直接对应
  - 区别：他们操作的是数据组成（real vs synthetic 混合比），TRE 操作的是单个轨迹的任务相关结构密度

#### DEEP_READ #3｜2602.15543｜Selective Perception for Robot: Task-Aware Attention in Multimodal VLA
- **年份：** 2026-02
- **一句话推荐理由：** 提出动态信息融合框架，根据文本指令预测多视角相机视图的 **任务相关性**，有选择性地衰减低效用视图的计算量——直接实践了「计算分配与任务信息含量成正比」的 TRE 理念。
- **方法：** 轻量级自适应路由架构 + VLM 自动标注 pipeline。路由网络实时分析文本 prompt 和手腕相机观测，预测各视图的任务相关性，实现按需计算。
- **关键结果：** 在真实机器人操作场景中显著提升推理效率和操作性能
- **与 TRE 的关联：**
  - 概念层面最接近「task-relevant information gating」
  - 区别在于：它聚焦于多视图融合层面的计算分配（per-view），TRE 聚焦于 trajectory 层面（per-demonstration）
  - 可以作为 TRE 的「视图选择」变体思路

### 竞品对照提醒
**Level 1 已有竞品（TRE 项目）：**
- ADO (2410.11820) — Adaptive Data Optimization
- Self-Play Learnable Info Gain (2603.02218)

**Level 1 新增竞品追踪：**
- **MI-Based Data Curation (2502.08623)** ← 🆕 今日 DEEP_READ 新增（最接近的竞品——直接使用 MI 衡量数据质量）
- **CIFT (2509.24797)** ← 🆕 今日 DEEP_READ 新增（信息保真度 proxy + 相变检测）
- **Selective Perception (2602.15543)** ← 🆕 今日 DEEP_READ 新增（任务导向计算分配）

### 补充
- 今日 Brave Search API 不可用（key 未配置），搜索通过 arXiv 直接 HTTP 抓取完成
- 共检索 20 条搜索线，收集 142 个候选 arXiv ID，逐篇检查标题/摘要
- 3 篇 DEEP_READ + 15 篇 SKIM_ONLY，其余为 REJECT
- 检查发现无新的 epiplexity 原始论文 (2601.03220)、ADO (2410.11820) 或 Self-Play LIG (2603.02218) 的直接 follow-up
