## 🔔 每日论文更新 — 2026-05-16
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/低数据/强 OOD 的机器人策略学习中，比数据量本身更能解释成功率与样本效率」。

### 📊 今日发现（38 篇候选，去重后全新）
本周 arXiv cs.RO 新增 38 篇论文，其中：
- **DEEP_READ：0 篇**
- **SKIM_ONLY：6 篇**
- **REJECT：32 篇**

### 🆕 SKIM_ONLY 论文（与 TRE 方向部分相关）

**① WarmPrior (2605.13959)** — 流匹配策略时序先验
- 作者：待查（arXiv 2026-05-09）
- 一句话推荐：使用动作历史构建时序 WarmPrior，显著提升流匹配机器人策略的成功率。直接相关于 TRE 从历史轨迹中提取可复用结构的核心思路。
- 与 TRE 连接点：从轨迹历史中提取"时间上有意义的方向"作为更好的先验，而非均匀采样。与 TRE 框架强烈共鸣。

**② DSSP (2605.14598)** — 全历史编码的扩散状态空间策略
- 一句话推荐：SSM 压缩全轨迹历史，解决长程任务中的状态模糊问题。概念上类似 TRE 从原始轨迹字节中提取任务相关结构。
- 与 TRE 连接点：关注"如何在长轨迹中保留关键信息结构"，是 TRE 度量框架的潜在实验床。

**③ IntentVLA (2605.14712)** — 短-horizon intent 建模
- 一句话推荐：编码近期 observation 为压缩 intent 表征，减少多模态数据导致的 chunk 间冲突。为 TRE 数据异质性分析提供参考。
- 与 TRE 连接点：多模态数据下"同一 observation 不同 intent"的问题正是 TRE 想要量化测量的。

**④ Hand-in-the-Loop (2605.15157)** — 人在环 Dexterous VLA
- 一句话推荐：通过干预纠正解决 VLA  dexterous manipulation 中的复合误差问题。数据质量方向相关但非 TRE 核心。

**⑤ Ergodic Imitation (2605.13996)** — 遍历性模仿学习
- 一句话推荐：环境变化时用遍历性指标引导探索，保持对演示的依赖。为 TRE 的分布偏移场景提供参考。

**⑥ Active Perception BC (2605.14106)** — 低分辨率自视觉主动感知行为克隆
- 一句话推荐：低分辨率自视觉任务下的主动感知行为克隆。计算受限场景的相关工作，但过于 niche。

### 竞品对照提醒
Level 1：NoiseGate (2605.07794)、ACA/Escaping Diversity Trap (2605.07381)、FrameSkip (2605.13757) 仍为 TOP 候选。今日无新的直接 follow-up。

### 🔍 Epiplexity 追踪状态
- 原始论文 (2601.03220)：2026-01 无机器人直接 follow-up
- 本周：无新的 epiplexity 机器人交叉论文
- 领域趋势：VLA 效率（token 压缩/历史建模/动作选择）持续热门，多条独立路径指向 TRE 核心问题

### 💡 本周小结
今日是连续第 N 个无直接 epiplexity follow-up 的工作日。VLA 领域正从"训练更多数据"转向"选择更好的训练帧/历史/先验"，这正是 TRE 的核心问题空间。建议下一步重点关注 FrameSkip (2605.13757) 的完整分析，以及 WarmPrior (2605.13959) 与 TRE 框架的正式对接。