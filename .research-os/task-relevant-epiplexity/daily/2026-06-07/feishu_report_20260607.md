## 🔔 每日论文更新 — 2026-06-07
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

### 🆕 新论文（0 篇，去重后确认全新）
**本日 DEEP_READ = 0。**

这是值得注意的空档：2026-06-01 至 06-07 的 arXiv cs.RO 共 ~365 篇新投稿，经42 篇重点候选评估，38 篇真正全新，0 篇达到 TRE 核心相关度。

**本日 SKIM_ONLY Top-5（值得浏览但非核心）：**

| arXiv ID | 标题 | 一句话推荐理由 |
|---|---|---|
| 2606.03847 | DVAC: Denoising-Variance Adaptive Chunking | **最接近 TRE 概念**：用去噪方差作为内在信号，自适应决定 replan 频率；inference-time 的信息论信号，思路最接近"用模型侧 proxy 判断何时该投入计算" |
| 2606.06323 | VOLT: Vision and Language Trajectory Segmentation for Faster-than-Demonstration | 通过 VLM 分割轨迹，决定哪段可以加速/需要减速后选择性降采样；**轨迹数据再利用**思路与 TRE 的"从轨迹提取任务相关结构"有弱关联 |
| 2606.03598 | PHASER: Phase-Aware Semantic Experience Replay for VLAs | **相感知的子技能采样**：保证所有子技能等内存支持 + 遗忘风险动态优先级；直接研究"哪些轨迹阶段更值得保存/重放"，与 TRE 数据选择有概念交集 |
| 2606.05468 | FlowPRO: Reward-Free Fine-Tuning of Flow-Matching VLAs | **无需奖励设计的 VLA 微调**：Preference Optimization + sparse corrections → dense per-state supervision；compute-bounded VLA 适配的样本效率方法 |
| 2606.03985 | Humanoid-GPT (CVPR 2026) | 20 亿帧运动语料库 + GPT-style Transformer →零样本泛化；**规模 vs泛化**的直接证据，与"数据量≠数据效率"论点相关 |

###竞品对照提醒
- **Level 1（CIVIL/AutoFocus-IL/OREO/CAGE）**：本日无新论文归属此类。
- **TRE 项目内（ADO/Self-Play Learnable Information Gain）**：本日无直接后续工作。

### 本日关键洞察
**TRE 方向出现"采集-发现空窗"**：近一周的 robot learning 新工作集中在：
1. **VLA 微调方法**（FlowPRO, PHASER, GLOVES）—— 如何 adaptation 而非 data complexity
2. **世界模型 + 仿真数据合成**（PiL-World, RoboDream, GRAIL）—— 扩大数据来源但不度量数据结构
3. **人形机器人**（HANDOFF, DexFuture, LadderMan, Human2Humanoid）—— 形态和控制架构，非数据理论
4. **速度/计算控制**（TempoVLA, DVAC, VOLT）—— inference-time compute allocation，与 TRE 有弱类比但非同一问题

**直接缺失的方向**：信息论数据复杂度 / MDL 机器人策略 / learnable information 度量 / epiplexity 追踪。

### 搜索覆盖率说明
- `site:openreview.net` 和 `site:proceedings.mlr.press` 搜索因 DuckDuckGo API 限制返回 0 结果（kimi provider + SearXNG 未配置 + Brave API 无 key）
- 主要搜索路径：arXiv cs.RO 全文列表 + arXiv 关键词检索
- 建议：考虑补充 NeurIPS/ICML/ICLR OpenReview 页面直接访问，以覆盖已发表顶会论文

browser_resource_report: `cleanup_status: completed`（使用 web_fetch 而非 browser tabs，无标签页资源占用）