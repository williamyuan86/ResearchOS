## 🔔 每日论文更新 — 2026-05-24
项目：Task-Relevant Epiplexity for Compute-Bounded Robot Learning (TRE)

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

### 🆕 新论文（0 篇 DEEP_READ 候选）

本周 arXiv cs.RO 新投稿（5月22日批次，共 74 篇：38 新投稿 + 15 交叉投稿 + 21 替换）中，**未发现 epiplexity 直接相关、数据结构度量、TRE proxy 或 MDL 机器人论文**。

6 篇 SKIM_ONLY 候选（效率方法 / VLA 架构 / 数据选择相关但非 TRE 核心）：

| 论文 | arXiv ID | 简要 |
|------|----------|------|
| Understanding Multimodal Failure in Action-Chunking BC | 2605.22493 | 分析 action-chunking BC 中多模态参数化的不同失败模式 |
| Action with Visual Primitives (AVP) | 2605.22183 | VLA 架构，visual-primitive 接口，report 27.61% 效率提升 over π0.5 |
| Beyond Pixels: Learning Invariant Rewards | 2605.22123 | 从少至 5 个示范学不变奖励，零样本 OOD 泛化 |
| EvoScene-VLA | 2605.21862 | 跨 action chunk 的循环场景状态，VLA 架构效率改进 |
| SOMA: Spatial Memory for Out-of-Vision Manipulation | 2605.22221 | VLA 空间记忆架构 |
| CoRMA: Contrastive RMA for Sim-to-Real | 2605.22321 | 接触式 sim-to-real 域适应 |

### 追踪论文状态
- **arXiv:2601.03220** (Epiplexity 原始论文) → 无后续/引用工作
- **arXiv:2410.11820** (Adaptive Data Optimization) → 无更新
- **arXiv:2603.02218** (Self-Play Learnable Information Gain) → 无更新
- **SmolVLA / LightDP / OpenVLA-OFT** → 本周无新论文

### 竞品对照提醒
Level 1 竞品：CIVIL/AutoFocus-IL/OREO/CAGE (LSIP 项目)；ADO / Self-Play Learnable Information Gain (TRE 项目)
本次未发现新竞品论文。

### 备注
本周 cs.RO 新投稿以 VLA 架构改进、空中/地面机器人规划优化、自动驾驶、多机器人系统为主。与 TRE 核心方向（数据结构度量、可学习信息量代理、计算受限策略学习）的交集为空。建议继续监控下周批次。
