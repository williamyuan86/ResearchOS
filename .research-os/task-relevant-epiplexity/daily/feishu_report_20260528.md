## 🔔 每日论文更新 — 2026-05-28
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

### 🆕 新论文（2 篇，去重后确认全新）

**DEEP_READ #1 — 直接挑战 TRE 核心假设**
- **标题：** A Controlled Counterexample to Strong Proxy-Based Explanations of OOD Performance
- **arXiv：** 2605.11554 | **年份：** 2026
- **一句话推荐理由：** 这篇论文是 TRE 项目的"必须阅读但令人不安"型：它用受控实验证明了"epiplexity-style proxy 对于总体结构可以失效——它可以无法追踪真正驱动 OOD 性能的任务相关结构"。这直接触及 TRE 的核心主张：如果 TRE proxy 不追踪任务相关结构，TRE 的整个论证就需要更强的边界条件。这篇论文是 TRE 论文审稿人必然会引用来质疑你的工作，你需要正面回应它。
- **关键发现：** 总体结构 proxy 排名可以与任务相关结构排名在 OOD 探测精度上发生反向分歧（2/3 种子）。

**DEEP_READ #2 — 任务相关结构可辨识性的方法论基础**
- **标题：** Learning What Matters: Adaptive Information-Theoretic Objectives for Robot Exploration
- **arXiv：** 2605.12084 | **年份：** 2026
- **一句话推荐理由：** QoEED（Quasi-Optimal Experimental Design）用 Fisher 信息矩阵的特征空间分析解决了一个 TRE 方法论上的核心问题：如何在高维机器人系统中区分"可学习的（可辨识的）信息"与"不可学习的（干扰的）信息"。这对 TRE proxy 的设计至关重要——如果不知道哪些参数方向是可辨识的，就无法设计有效的任务相关结构度量。
- **关键方法：** 通过 Fisher 信息的特征向量分析识别可辨识子空间，在导航和操作任务上，可辨识方向选择带来 +35.23% 提升，干扰抑制带来 +21.98% 提升。

### 竞品对照提醒
Level 1：CIVIL/AutoFocus-IL/OREO/CAGE（LSIP 项目）；ADO / Self-Play Learnable Information Gain（TRE 项目）
- 若新论文属于这些类，请重点标注。

**今日新增 SKIM_ONLY 论文（5 篇）：**
- 2605.28812：Sim-to-Real Dexterous Manipulation with Physics-Grounded Contact Representation — CoP 物理锚定触觉表征，零样本 sim-to-real，不是数据效率问题
- 2605.28736：Imitation Learning for Robot Assistance in Open Surgery — 多策略基准（ACT/Diffusion Policy/SmolVLA/π0），π0 数据效率最高但非结构度量
- 2605.28486：Vision-Language-Action Model for Bimanual Magnetically Actuated Microrobot Manipulation — Mag-VLA + LoRA，效率在架构不在数据
- 2605.28442：COTRATE — 在线自监督可通行性估计，跨平台迁移，不是任务相关结构度量
- 2605.28654 / 2605.28330 / 2605.28033：REJECT（UAV 路径规划 / MPPI 风险校准 / 示教方式比较）

**搜索覆盖率说明：**
- OpenReview / 官方 proceedings 搜索因 API 限制（429 rate limit / "missing term" 错误）未能正常执行，所有论文均来自 arXiv 补充路径
- 需在后续 session 补充 CoRL / RSS / ICRA 官方 proceedings 追踪