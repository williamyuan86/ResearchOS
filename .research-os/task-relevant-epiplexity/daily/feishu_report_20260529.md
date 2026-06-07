## 🔔 每日论文更新 — 2026-05-29
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

### 🆕 新论文（3 篇，去重后确认全新）

**均为 SKIM_ONLY（与 TRE 概念共振，无 DEEP_READ）**

1. **PrimitiveVLA** — arXiv:2605.28634 (2026)
   推荐理由：Primitive-centric disassemble-and-assemble 框架，将演示轨迹拆解为可复用 motion primitives。直接对应 TRE 的「轨迹中可提取的结构化信息」概念——通过控制模型容量来约束什么结构是可复用的。

2. **What Frozen VLAs Already Know About Success** — arXiv:2605.28527 (2026)
   推荐理由：Linear probes on frozen VLA representations 提取 success-predictive information（Pi0.5 成功率从 26.7% → 44.3%）。方法论上与 TRE proxy 评估高度共鸣：两者都在问「给定固定模型/数据，什么信息是可提取的」。

3. **Kinodynamic Trajectory Manifold for Fast Catching** — arXiv:2605.28462 (2026)
   推荐理由：低维轨迹流形压缩成功的 catching 轨迹结构，在固定 compute budget 下实现 zero-shot 投放。与 TRE 核心假设共鸣：决定成功率的不是原始轨迹数量，而是能从轨迹中提取的可复用结构维度。

### 竞品对照提醒
Level 1：CIVIL/AutoFocus-IL/OREO/CAGE（LSIP 项目）；ADO / Self-Play Learnable Information Gain（TRE 项目）
本次无新增 DEEP_READ，3 篇 SKIM_ONLY 均属「效率导向 VLA / 运动结构压缩」方向，独立汇聚于 TRE 核心假设。

### 🔍 browser_resource_report
- `cleanup_status`: no_active_session（browser 已 stop，session 已 cleanup）
- `tabs_closed`: 1（搜索结果 tab 打开后即关闭）
- `tabs_after`: 0
- `reused_existing_tabs`: 0（无现有标签可复用）
- `leaked_tabs_detected`: 无
- 说明：Google/OpenReview 搜索因网络封锁（ERR_CONNECTION_CLOSED）无法执行；Brave Search 因无 API key 不可用；本次搜索全部通过 arXiv listing 直接扫描完成。