# 🔔 每日论文更新 — 2026-05-01
## 项目：bimanual-microassembly-phd

> **执行时间**：2026-05-01 06:00 (Asia/Shanghai)  
> **执行过程**：三路发现 → 快速分诊 → 资产去重 → 知识图谱更新  
> **状态**：✅ 完成

---

## 🆕 新论文（5 篇，去重后确认全新）

去重后确认为全新论文，未在现有知识图谱和资产库中出现。

| # | 论文ID | 标题 | 年份 | 会议/期刊 | arXiv ID | 推荐理由 |
|---|--------|------|------|-----------|----------|---------|
| 1 | D01 | **BiCICLe: Bimanual Robot Manipulation via Multi-Agent In-Context Learning** | 2026 | arXiv | 2604.20348 | ⭐⭐⭐⭐⭐ **多智能体 ICL** — 首个将 LLM 多智能体框架引入双臂操作的系统，Leader-Follower 解耦 + Arms Debate + LLM-as-Judge 轨迹选择，TWIN 基准 71.1% 成功率 |
| 2 | D03 | **Decoupled Interaction Framework for Bimanual Manipulation** | 2025 | arXiv | 2503.09186 | ⭐⭐⭐⭐ **解耦双臂框架** — 独立模型控制单臂处理非协调任务，选择性交互模块处理协调任务，比 SOTA 高 23.5%、仅 1/6 模型量 |
| 3 | D04 | **DexMan: Bimanual Dexterous Manipulation from Human & Generated Videos** | 2025 | arXiv | 2510.08475 | ⭐⭐⭐⭐⭐ **视频模仿+灵巧手** — 端到端从人类视频迁移到人形机器人灵巧手技能，无需标定/动捕，OakInk-v2 成功率提升 19% |
| 4 | D05 | **PerAct2: Bimanual Manipulation Benchmark on RLBench** | 2024 | arXiv | 2512.04308 | ⭐⭐⭐⭐ **基准评测** — RLBench 双臂扩展，13 任务 23 变种，PerAct2 语言条件行为克隆策略 |
| 5 | D06 | **ManipTrans: Dexterous Bimanual Manipulation via Residual Learning** | 2025 | CVPR | 2503.21860 | ⭐⭐⭐⭐ **残差迁移** — 两阶段（轨迹模仿预训练+残差微调），CVPR 2025，DexManipNet 3.3K episodes |

### 推荐优先级

**第一梯队（本周深入）**：D01, D04
- D01（BiCICLe）：多智能体 ICL 框架最新工作，非常契合项目基础模型方向
- D04（DexMan）：视频→灵巧手迁移，直接解决数据采集瓶颈

**第二梯队（次周跟进）**：D03, D05, D06
- D03（解耦框架）：双臂协调+非协调任务分离的理论贡献
- D05（PerAct2）：基准工作，有代码
- D06（ManipTrans）：CVPR，已发表，有参考价值

---

## ⚠️ 去重确认（1 篇，已在资产中）

| ID | 标题 | arXiv ID | 资产位置 |
|----|------|----------|---------|
| D02 | Learning Bimanual Manipulation via Action Chunking and Inter-Arm Coordination with Transformers | 2503.13916 | paper_arxiv_2503_13916.json |

---

## 🔍 三路搜索摘要

### 路径1：顶会高引搜索
- **搜索词**：bimanual manipulation, dexterous manipulation, dual-arm coordination, micro-assembly, deformable object
- **来源**：arXiv cs.RO 近两年新工作
- **发现数**：6 篇（1 篇已知，5 篇全新）

### 路径2：顶尖科学家追踪
- **目标**：Sergey Levine, Chelsea Finn, Pieter Abbeel, Jeff Clune, NVIDIA Robotics
- **发现**：相关论文已进入知识图谱，本日未发现全新高相关工作

### 路径3：Hacker News 热帖
- **当日 AI/ML/Robotics 热帖**：无直接涉及双臂操作原始论文
- **相关热点**："Spatial intelligence is AI's next frontier" (45880939) — 涉及机器人空间智能

---

## 📊 资产更新

- 新注册论文：5 篇（paper_arxiv_*.json）
- 知识图谱：+5 论文节点，总计 71 篇
- 搜索日志：`.research-memory/searches/2026-05-01/search_20260501_bimanual_daily.csv`
- 图谱快照：`.research-memory/graphs/exports/bimanual-microassembly-phd-graph-20260501.json`

