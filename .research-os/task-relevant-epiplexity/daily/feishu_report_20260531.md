## 🔔 每日论文更新 — 2026-05-31
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

### 🆕 新论文（1 篇，去重后确认全新）

**DEEP_READ**

- **arXiv:2605.28527** | 2026-05-27 | Jiachen Zhang, Junnan Nie, Junyi Lao et al.
  > **What Frozen VLAs Already Know About Success: A Probing Study of Value-Like Structure in Foundation Robot Policies**
  > 一句话推荐理由：直接探究冻结 VLA 表征从轨迹中抽取了何种任务结果信息——线性探针可从 OpenVLA/Pi0.5/DINOv2/CLIP 特征中可靠预测成功/失败结果，无需重新训练 policy，且 test-time selector 将 Pi0.5 成功率从 26.7% 提升至 44.3%。这直接验证了 TRE 核心假设：**模型从轨迹中抽取的「成功信号结构」是可测量的**，且可以在推理时用于筛选更好的 action prefix。
  > TRE 连接：与 TRE 高度相关——两篇论文都在问「模型从轨迹中抽取了什么任务相关信息」。本文提供了首个实证：冻结 VLA 表征本身就编码了可读出的成功信号，可作为 TRE proxy 的直接候选。

### 🔍 本轮发现摘要

- 扫描范围：arXiv cs.RO 近 5 天列表（约 289 篇）
- 候选评估：20 篇（含已知资产过滤后 18 篇 genuine new）
- DEEP_READ：1 篇（2605.28527）
- SKIM_ONLY：6 篇（含 CGPO/PrimitiveVLA/MonoDuo/SPRINT 等效率相关）
- REJECT：8 篇（非机器人/控制理论/硬件/状态估计）
- 已知资产命中：2 篇（BORA / SafeContract）
- 未获取（arXiv 限速）：2605.303xx、2605.299xx、2605.298xx 等，需下轮补查

### 浏览器资源回收
- `cleanup_status`: 执行了浏览器 stop（OpenClaw 内置 browser 已停止）
- `tabs_closed`: 1（主动停止浏览器）
- `tabs_after`: 0
- `reused_existing_tabs`: 0（因 Google 搜索被限流，未能有效利用浏览器标签复用）
- `leaked_tabs_detected`: 无

### 竞品对照提醒
Level 1：CIVIL/AutoFocus-IL/OREO/CAGE（LSIP 项目）；ADO / Self-Play Learnable Information Gain（TRE 项目）
本轮 DEEP_READ 论文 2605.28527 属于 **VLA 表征探测** 方向，非上述竞品类，但直接支持 TRE 的核心假设验证。