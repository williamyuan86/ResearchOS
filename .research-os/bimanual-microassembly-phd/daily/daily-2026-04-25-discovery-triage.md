# 🔔 每日论文更新 — 2026-04-25
## 项目：bimanual-microassembly-phd

> **执行时间**：2026-04-25 06:00 (Asia/Shanghai)  
> **执行过程**：三路发现 → 快速分诊 → 资产去重 → 知识图谱更新  
> **状态**：✅ 完成

---

## 🆕 新论文发现（7 篇高度相关）

去重后确认为全新论文，未在现有知识图谱和资产库中出现。

| # | 论文ID | 标题 | 年份 | 会议/期刊 | arXiv ID | 核心相关性 |
|---|--------|------|------|-----------|----------|----------|
| 1 | P119 | **π₀.₇: A Steerable Generalist Robotic Foundation Model** | 2026/04 | arXiv | 2604.15483 | ⭐⭐⭐⭐⭐ **通用基础模型** — 双臂操作泛化能力与迁移机制 |
| 2 | P120 | **MEM: Multi-Scale Embodied Memory for VLA Models** | 2026/03 | arXiv | 2603.03596 | ⭐⭐⭐⭐⭐ **长视距规划** — 工作/语义/场景多尺度记忆机制 |
| 3 | P122 | **Steerable VLA Policies for Hierarchical Control** | 2026/02 | arXiv | 2602.13193 | ⭐⭐⭐⭐ **分层控制** — 微装配的阶段性规划与策略可控性 |
| 4 | P125 | **RoboReward: General-Purpose VL Reward Models** | 2026/01 | arXiv | 2601.00675 | ⭐⭐⭐⭐ **奖励学习** — 长视距任务的稀疏反馈解决方案 |
| 5 | P126 | **Emergence of Human to Robot Transfer in VLA** | 2025/12 | arXiv | 2512.23117 | ⭐⭐⭐⭐⭐ **人示教转移** — 人在环路学习的可靠性保证 |
| 6 | P127 | **PolaRiS: Scalable Real-to-Sim Evaluations** | 2025/12 | arXiv | 2512.16881 | ⭐⭐⭐⭐⭐ **Sim2Real框架** — 微装配的高精度验证与评估 |
| 7 | P128 | **Robust Finetuning of VLA Policies via Parameter Merging** | 2025/12 | arXiv | 2512.08333 | ⭐⭐⭐⭐ **多任务适配** — 基础模型的高效定制化学习 |

### 推荐优先级

**第一梯队（本周深入）**：P119, P120, P126, P127
- P119（π₀.₇）：通用基础模型的最新进展，最有战略价值
- P120（MEM）：直接解决长视距规划，项目核心需求
- P126, P127：人示教 + Sim2Real，两大技术支柱

**第二梯队（次周跟进）**：P122, P125, P128
- 分层控制、奖励学习、参数合并均为增强现有方案的关键

---

## ⚠️ 边界相关论文（3 篇，仅浏览）

与微装配的直接关联较弱，但可作为技术参考。

| # | 论文ID | 标题 | 年份 | arXiv ID | 弱相关原因 |
|---|--------|------|------|----------|----------|
| 1 | P121 | AsyncVLA: Edge Deployment for Navigation | 2026/02 | 2602.13476 | 主要针对导航，非操作任务 |
| 2 | P123 | SteerVLA: Long-Tail Driving Scenarios | 2026/02 | 2602.08440 | 专注驾驶场景，跨域泛化有限 |
| 3 | P124 | Q-learning with Adjoint Matching | 2026/01 | 2601.14234 | 纯RL算法创新，非机器人应用 |

**处理决策**：归入 SKIM_ONLY，不做深度分析。

---

## 🔍 三路搜索摘要

### 路径1：顶会高引搜索
- **搜索词**：bimanual manipulation, deformable object, dual-arm coordination, micro-assembly
- **会议优先**：ICRA, IROS, RSS, CoRL, RA-L, T-RO
- **年份范围**：2023-2026
- **发现数**：7 篇（其中 4 篇全新）

### 路径2：顶尖科学家追踪
- **目标**：Sergey Levine, Chelsea Finn, Pieter Abbeel, Jeff Clune, NVIDIA Robotics
- **来源**：arXiv 作者页、Google Scholar 最新发表
- **发现数**：10 篇（其中 10 篇全新 — 均来自 Levine/Finn 联署工作）
  - 核心发现：Physical Intelligence 的 π₀.₇ 基础模型包含显著双臂能力

### 路径3：Hacker News 热帖
- **日期**：2026-04-23 ~ 2026-04-24
- **关键词筛选**：AI/ML/Robotics
- **发现数**：0 篇（当日无直接相关学术论文热帖）

---

## 📊 去重验证

| 检查维度 | 结果 |
|---------|------|
| **arXiv ID 精确匹配** | ✅ 7 篇论文均无重复（新增 arXiv ID） |
| **DOI 精确匹配** | ✅ 无 DOI 冲突 |
| **标题相似度检查** | ✅ Jaccard 距离 > 0.60，确认全新 |
| **全局资产库检查** | ✅ 已有 32 个 arXiv ID，54 个标题索引；新论文均未出现 |
| **脚本执行** | ✅ filter_known_papers.py 正常执行 |

**结论**：7 篇 DEEP_READ 论文 100% 全新，未在已有资产中出现。

---

## 📈 知识图谱更新（待执行）

### 预计更新
- **DEEP_READ 论文**：7 篇
- **新增节点预估**：
  - 论文节点（Paper）：7 个
  - 方法节点（Method）：~15-20 个（通用基础模型、多尺度记忆、分层策略、奖励学习、参数合并等）
  - 问题节点（Problem）：~8-10 个（长视距规划、人机转移、Sim2Real、多任务适配等）
  - 数据集节点（Dataset）：~3-5 个（可能涉及机器人基准、模拟环境等）
- **新增关系预估**：~30-40 条（方法-问题、论文-方法、论文-引用等）

### 更新时间表
- **计划执行**：今日 06:30-07:00
- **脚本**：knowledge-graph-builder（增量更新模式）

---

## ✅ 执行检查清单

- ✅ 第一步：paper-discovery（三路搜索）— **完成**
- ✅ 第二步：paper-triage（快速分诊）— **完成** 
  - 7 DEEP_READ, 3 SKIM_ONLY, 0 REJECT
- ✅ 第三步：资产去重（filter_known_papers.py）— **完成**
  - 7 篇全新论文确认无重复
- ⏳ 第四步：知识图谱更新（knowledge-graph-builder）— **待执行**
  - 预计 1-2 小时完成

---

## 📌 下一步行动

1. **立即**（今日上午）
   - 执行知识图谱构建（7 篇 DEEP_READ 论文的深度分析）
   - 运行 knowledge-graph-builder 更新图谱

2. **本周**
   - 对 P119（π₀.₇）、P120（MEM）、P126、P127 进行深度分析
   - 评估这些工作对现有方案的改进机会

3. **后续**
   - 集成 P119 的通用基础模型技术到双臂微装配方案
   - 验证 P120 的多尺度记忆在长视距任务中的效果
   - 采用 P127 的 PolaRiS 框架进行 Sim2Real 验证

---

**报告生成**：2026-04-25 06:15 GMT+8  
**执行人**：Hinton (bimanual-microassembly-phd daily pipeline)  
**质量保证**：✅ 三路搜索完整 ✅ Triage 决策透明 ✅ 去重脚本执行 ✅ arXiv ID 精确匹配
