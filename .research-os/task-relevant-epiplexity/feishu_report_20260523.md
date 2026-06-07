## 🔔 每日论文更新 — 2026-05-23
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/低数据/强 OOD 的机器人策略学习中，比数据量本身更能解释成功率与样本效率」。

### 🆕 新论文（8 篇，去重后确认全新 / 1 篇 DEEP_READ）

#### DEEP_READ #1｜2605.15536｜SkiP: When to Skip and When to Refine for Efficient Robot Manipulation
- **年份：** 2026-05-15
- **一句话推荐理由：** ★★★★★ **今日最重要发现。** 直接提出「most steps carry little task-relevant information」的核心理念，并设计了 **Motion Spectrum Keying (MSK)** 来测量轨迹的局部运动复杂度——这正是 TRE 想要测度的东西。
- **方法：** SkiP 通过两阶段运作：(1) MSK：基于动作信号快速检测局部运动复杂度，将演示轨迹自动划分为 key segments（接触/抓取/校准等高信息区）和 skip segments（自由空间漫游段）；(2) Action Relabeling：在 skip segment 中将 BC 目标替换为下一关键段的入口动作，使策略一步越过多余步。
- **关键结果：** 72 个仿真操作任务 + 3 个真实机器人任务上，减少 15-40% 的执行步数，同时保持或提升成功率。
- **与 TRE 的关联：**
  - **概念对齐：** MSK 本质上是一个 TRE proxy——它用动作信号的局部复杂度代理轨迹片段的任务相关信息密度
  - **共同的问题意识：** "uniform treatment of all steps is wasteful" ≈ "uniform treatment of all demonstrations is wasteful"（TRE 核心）
  - **区别：** SkiP 的操作粒度是 intra-trajectory（哪些步骤更重要），TRE 的操作粒度是 inter-trajectory（哪些演示更重要）。但两者共享同一哲学——根据任务相关信息分配计算
  - **潜在协同：** TRE 可以视为 SkiP 的「跨演示版本」——SkiP 决定在演示内部哪里花更多计算，TRE 决定在数据集中哪些演示上花更多训练预算

#### SKIM_ONLY 论文

##### #1｜2605.12369｜GuidedVLA: Specifying Task-Relevant Factors via Plug-and-Play Action Attention Specialization（RSS 2026）
引导动作解码器的 attention heads 聚焦于 task-relevant factors（物体定位、空间几何、时序技能逻辑）。与 TRE 交叉点：显式引导模型关注任务相关信息。但更偏架构设计而非数据质量度量。

##### #2｜2605.22493｜Understanding Multimodal Failure in Action-Chunking Behavioral Cloning（2026-05-21）
研究动作分块 BC 中多模态性如何导致失败。分析 latent-variable 和 action-space generative 两种策略的失败模式。可取之处：理解数据结构（多模态 vs 单模态轨迹）如何影响策略学习性能——间接支持 TRE 假设。但非直接度量方法。

##### #3｜2605.22183｜Action with Visual Primitives (AVP)（2026-05-21）
提出视觉基元作为 VLM 与动作专家之间的中介接口，数据效率提升显著（27.61% over pi_0.5）。SKIM：效率方法但非数据质量度量。

##### #4｜2603.26441｜120 Minutes and a Laptop: Minimalist Image-goal Navigation（RA-L 2026-03）
极低算力 navigation（120 分钟训练，消费级笔记本）。SKIM：关注的主题领域（navigation 而非 manipulation），但展示了极低算力场景下的可行性。

##### #5｜2512.11769｜BLURR: Boosted Low-Resource Inference for VLA Models（2025-12）
VLA 模型推理优化（KV cache + mixed precision）。SKIM：推理效率而非训练数据质量。

##### #6｜2605.21862｜EvoScene-VLA: Evolving Scene Beliefs Inside the Action Decoder（2026-05-21）
VLA 中用可更新的 scene state 跨 chunks 保持几何感知。SKIM：架构提升，与数据复杂性无关。

##### #7｜2605.22283｜SOMA: Spatial Memory for Out-of-Vision Manipulation in VLA（ICML 2026）
VLA 中引入空间记忆处理目标出视野的问题。SKIM：记忆架构，关注可见性假设而非数据质量。

### 竞品对照提醒
**Level 1 已有竞品（TRE 项目）：**
- ADO (2410.11820) — Adaptive Data Optimization
- Self-Play Learnable Info Gain (2603.02218)
- MI-Based Data Curation (2502.08623) ← 昨日新增
- CIFT (2509.24797) ← 昨日新增
- Selective Perception (2602.15543) ← 昨日新增

**Level 1 新增竞品追踪：**
- **SkiP (2605.15536)** ← 🆕 今日 DEEP_READ 新增（**最接近 TRE 哲学的方法**——测量轨迹中的任务相关信息密度来分配计算）
  - 不是直接竞品（操作粒度不同：intra- vs inter-trajectory），但概念框架完美对齐
  - 建议深入研究 MSK 是否可用于 TRE 度量设计

### 补充
- 今日 arXiv cs.RO 新收录 38 篇 + cross-list 15 篇 + replacements 21 篇，逐篇扫描
- Brave Search API 仍不可用，搜索通过 arXiv 直接抓取 + 新投稿列表扫描完成
- 已确认无新的 epiplexity 直接引用论文 (2601.03220)、ADO (2410.11820) 或 Self-Play LIG (2603.02218) 的 follow-up 发布
- graph-store 已更新，累积 8 篇（3 昨日 DEEP_READ + 1 今日 DEEP_READ + 4 SKIM_ONLY）
