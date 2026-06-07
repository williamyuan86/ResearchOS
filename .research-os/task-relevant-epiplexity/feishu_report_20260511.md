## 🔔 每日论文更新 — 2026-05-11
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/低数据/强 OOD 的机器人策略学习中，比数据量本身更能解释成功率」。

---

### 🔍 搜索覆盖
执行 5 路查询：
- "task-relevant information robot data efficiency"
- "compute budget robot policy data efficiency"
- "curriculum learning robot imitation data selection"
- "OOD generalization robot training data"
- "information theory robot policy data quality"

覆盖：arXiv cs.RO/cs.AI/cs.LG 2025-2026 相关论文

---

### 🆕 候选论文（共 20 篇，全新发现）

**高度相关（SKIM_ONLY 类）：**

**1. WM-DAgger** (arXiv:2604.11351, 2026)
- 主题：World Model + DAgger 数据聚合效率
- 推荐理由：核心解决「减少真实演示数据采集次数」——与 TRE 的低数据成本追求高度共鸣。World Model 承担 FLOPs，用 DAgger-style 纠正生成合成 expert 数据。
- 关键思想：把数据采集的 FLOPs 成本从「真人专家演示」转移到「世界模型生成」

**2. RoVer** (arXiv:2510.10975, 2025)
- 主题：Robot Reward Model as Test-Time Verifier
- 推荐理由：明确声明 VLA scaling data/model 太贵（prohibitively expensive），提出 test-time reward verifier 避免重训练。与 TRE 的 compute-bounded 约束直接共鸣。
- 关键思想：在推理时判断动作质量，把「数据质量判断」的 FLOPs 从训练时移到推理时

**3. FocusVLA** (arXiv:2603.28740, 2026)
- 主题：Focused Visual Utilization for VLA
- 推荐理由：VLA token 效率瓶颈——过多 visual tokens 使 attention 难以聚焦正确区域。通过 task-conditioned 视觉 token 选择，只保留任务相关信息。
- 关键思想（与 TRE 共鸣）：不是增加数据或模型规模，而是提高「每个 token 的任务相关力」

**中等相关（SKIM_ONLY 类）：**
- Compressor-VLA (2511.18950)：指令引导的视觉 token 压缩
- VLA-Pruner (2511.16449)：时序感知双层 token 剪枝
- Scaling World Model (2602.10983)：World Model scaling + OOD 泛化
- Sim-and-Human Co-training (2601.19406)：仿真+人类数据协同训练
- GLUE (2509.23220)：关键 patch 跟踪用于 IL OOD 泛化
- ReMem-VLA (2603.12942)：VLA 记忆机制

**低相关/间接（REJECT 类）：**
- Spotlighting Task-Relevant Features (2601.21416)：标题含 "task-relevant" 但实为表征学习
- 其他多机器人导航、视觉定位、数据集构建类工作

---

### ⚠️ 竞品对照提醒
**Level 1（CIVIL/AutoFocus-IL/OREO/CAGE — LSIP 项目）**
- 今日无新相关论文

**Level 2（ADO — arXiv:2410.11820 / Self-Play Learnable Information Gain — arXiv:2603.02218 — TRE 项目）**
- ADO：无新工作
- Self-Play Learnable Information Gain（2603.02218）：无新 follow-up

---

### 🔬 Epiplexity 直接 Follow-up 状态
**结论：无新的 epiplexity × robot learning 直接工作**

Epiplexity (arXiv:2601.03220, 2026-01) 自发布以来，尚未出现明确的机器人领域 follow-up 独立工作。目前的 VLA 效率研究方向（token compression/pruning/VLA-pruner 等）虽与 TRE 主题有共鸣，但方法论路径不同（架构层面 vs 数据度量层面）。

---

### 📊 今日总结
- 候选：20 篇（去重后确认全新）
- SKIM_ONLY：9 篇（均与 VLA 效率/数据效率相关）
- REJECT：11 篇（主题不匹配）
- DEEP_READ：0 篇（无直接高度相关新论文）
- Epiplexity 新 follow-up：**0 篇**

**趋势观察**：近期 VLA 效率方向持续热（token compression/pruning），多个独立工作从不同角度（指令引导、时序感知、双层剪枝）做视觉 token 选择——这正是 TRE 希望从「数据信息结构」角度切入的核心机会点。主流方向在「架构压缩」，TRE 在「数据选择/度量」，存在差异化空间。