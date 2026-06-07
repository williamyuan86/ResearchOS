## 🔔 每日论文更新 — 2026-05-30
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

### 🆕 新论文（0 篇 DEEP_READ，13 篇 SKIM_ONLY 去重后确认全新）

**均为 SKIM_ONLY（与 TRE 概念共振，无 DEEP_READ）**

1. **ElegantVLA** — arXiv:2605.29438 (2026)
   推荐理由：Intra-model dynamic compute scheduling——学习何时投入完整算力、何时复用已有计算结果。这是社区首次明确提出「模型内部动态计算调度」机制，本质上是 TRE 核心假设的工程实现。

2. **MARS Policy: Multimodality Only When It Matters** — arXiv:2605.29766 (2026)
   推荐理由：直接研究何时需要行为多模态、何时是计算浪费——匹配计算量与任务阶段信息密度的 TRE 对齐问题。

3. **VLAConf: Calibrated Task-Success Confidence for VLAs** — arXiv:2605.29605 (2026)
   推荐理由：从冻结 VLA 表征中提取任务成功率置信度——问的是「固定模型容量下可提取多少任务相关信息」，方法论上 TRE-adjacent。

4. **FineVLA: Fine-Grained Instruction Alignment** — arXiv:2605.27284 (2026)
   推荐理由：细粒度指令对齐在 token budget 下直接对应「固定算力约束下能从指令中提取多少任务结构」——VLA 效率问题的 TRE 版本。

5. **TPS-Drive: Task-Guided Representation Purification** — arXiv:2605.27038 (2026)
   推荐理由：VLM 计算预算下任务导向表征提纯——独立收敛于「任务引导信息密度」概念，与 TRE 核心假设完全共鸣。

6. **Sample-Efficient Diffusion-based RL with Critic Guidance** — arXiv:2605.30056 (2026)
   推荐理由：Critic 从轨迹中提取信息用于策略梯度——直接类比 TRE 从轨迹数据中提取任务相关结构的机制。

7. **BORA: Bridging Offline RL and Online Residual Adaptation for Dexterous VLA** — arXiv:2605.30226 (2026)
   推荐理由：离线 RL + 在线残差适应解决灵巧手 VLA 样本效率问题，与 TRE 关注样本效率的核心问题共鸣。

8. **VE2VF: Vision-Enabled to Vision-Free Distillation** — arXiv:2605.29564 (2026)
   推荐理由：视觉信息在固定模型容量下可压缩性/可迁移性——问的是「什么视觉信息在给定算力下是可提取的」。

9. **MonoDuo: Using One Robot Arm to Learn Bimanual Policies** — arXiv:2605.29298 (2026)
   推荐理由：单臂+人类协作生成双臂策略数据——用结构化数据合成解决数据稀缺，与 TRE 数据变换的核心思路共鸣。

10. **Can VLA Models Learn Continually without Forgetting?** — arXiv:2605.26820 (2026)
    推荐理由：VLA 训练数据 composition 决定哪些任务结构被保留/遗忘——与 TRE 数据选择直接影响可学习结构的假设对齐。

11. **Efficient On-policy Visual-RL via Stochastic Decoupled Policy Gradient** — arXiv:2605.26478 (2026)
    推荐理由：视觉 RL 算力约束下的样本效率问题，与 TRE 核心研究问题高度相关。

12. **Closing the Loop in Teleoperation: Episode-Level Data Quality Assessment** — arXiv:2605.26349 (2026)
    推荐理由：演示数据质量评估直接研究「什么使演示数据对策略学习任务相关」——TRE 数据质量判断的核心问题。

13. **PhyPush: One Push is All You Need for Sensorless Physical Property Estimation** — arXiv:2605.26284 (2026)
    推荐理由：物理引导 Transformer 从推动交互中提取物理属性信息——问的是「给定交互数据可提取什么任务相关信息」的 TRE 信息提取机制。

### 竞品对照提醒
Level 1：CIVIL/AutoFocus-IL/OREO/CAGE（LSIP 项目）；ADO / Self-Play Learnable Information Gain（TRE 项目）
本次无新增 DEEP_READ，13 篇 SKIM_ONLY 全部属「VLA 效率 / 计算调度 / 数据质量」方向。社区正在独立收敛于 TRE 核心假设，但没有直接引用或基于 Epiplexity 的工作。

### 🔍 browser_resource_report
- `cleanup_status`: single_tab_reused
- `tabs_closed`: 0
- `tabs_after`: 0（browser 已 close）
- `reused_existing_tabs`: true（单标签复用，3次页面导航）
- `leaked_tabs_detected`: 无
- 说明：搜索全部通过 arXiv cs.RO listing 页面完成（Fri May 29 1-43 + Wed May 27 104-143）。单标签复用，无外开标签。