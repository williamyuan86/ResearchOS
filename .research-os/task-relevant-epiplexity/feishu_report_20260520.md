## 🔔 每日论文更新 — 2026-05-20
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/低数据/强 OOD 的机器人策略学习中，比数据量本身更能解释成功率与样本效率」。

### 🆕 新论文（1 篇 DEEP_READ，去重后确认全新）

#### DEEP_READ #1｜2605.17077｜DeMiAn: How to Instruct Your Robot / Dense Language Annotations Power Robot Policy Learning
- **年份：** 2026-05-17
- **作者：** Bosung Kim, Ruiyi Wang, David Acuna, Jaehun Jung, Alexander Trevithick, Brandon Cui, Yejin Choi, Prithviraj Ammanabrolu
- **一句话推荐理由：** 首次系统性地将 **语言密度（language density）** 作为一种从固定演示数据中提取更多任务相关信号的手段，并研究了注释生成 FLOPs 与下游任务性能之间的计算效率前沿——直接对齐 TRE 的「固定预算下数据质量 vs 数据量」核心框架。
- **核心方法：** DeMiAn = VLM 重新标注演示片段（物理解释/场景构成/手臂姿态/推理四维度）+ 可学习的 instructor 在部署时按需生成注释（异步执行隐藏生成延迟）。在 100 万+机器人操作片段和 5 万 EgoVerse 人类视频上验证。
- **关键结果：** RoboCasa 上 instructor 提升 VLA 成功率 5 个点以上，无需收集新演示。跨场景合成域（如 EgoVerse→robot）同样受益。
- **与 TRE 的关联：** 
  - 语言密度 = TRE 代理的操作化：通过文本增强从相同数据中提取更多任务相关结构
  - 注释-策略计算前沿 = TRE 的 compute-bounded framing 的直接应用
  - 不同策略：FrameSkip/SkiP 是减少帧数（数据缩减），DeMiAn 是增强表示（数据增强），但目标函数一致——最大化每字节任务相关信号

### 竞品对照提醒
**Level 1 已有竞品（TRE 项目）：**
- ADO (2410.11820) — Adaptive Data Optimization
- Self-Play Learnable Info Gain (2603.02218)

**Level 1 现有竞品（LSIP 项目）：**
- CIVIL / AutoFocus-IL / OREO / CAGE

**Level 1 新增竞品（TRE 项目追踪）：**
- SkiP (2605.15536) ← 2026-05-19 DEEP_READ（动作变化率 = TRE 代理）
- FrameSkip (2605.13757) ← 2026-05-19 DEEP_READ（帧级任务相关度打分）
- **DeMiAn (2605.17077)** ← 🆕 今日新増 DEEP_READ（语言密度 = TRE 代理）

### 补充：今日 arXiv cs.RO 新提交概览
- **总量：** 74 篇新提交（日期 2026-05-17~18）
- **DEEP_READ：** 1 篇（DeMiAn）
- **SKIM_ONLY：** 4 篇（COAST、DyGRO-VLA、Key-Gram、Adaptive Capacity Allocation）
- **Epiplexity/ADO/Self-PlayLIG follow-up：** 今日无直接上下游工作

### 关于搜索质量
今日 Brave Search API 和 Semantic Scholar API 均因限流无法使用，搜索依赖 arXiv 直接 HTTP 抓取 + 精选 paper-by-paper 审查。40+ 篇论文已逐篇检查，余下 20 篇经标题过滤确认无关。
