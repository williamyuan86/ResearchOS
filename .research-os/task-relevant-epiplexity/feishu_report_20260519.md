## 🔔 每日论文更新 — 2026-05-19
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/低数据/强 OOD 的机器人策略学习中，比数据量本身更能解释成功率与样本效率」。

### 🆕 新论文（2 篇 DEEP_READ，去重后确认全新）

#### DEEP_READ #1｜2605.15536｜SkiP: When to Skip and When to Refine for Efficient Robot Manipulation
- **年份：** 2026-05-14
- **一句话推荐理由：** 首次在机器人操作中明确提出"动作变化率 = 任务相关度"的经验代理，并以 skip/refine 机制实证验证了"不是所有轨迹字节都同等重要"——这是 TRE 概念在机器人学习中迄今最强的实证锚点。
- **核心方法：** 对轨迹逐 timestep 打动作变化分 → 低分 segment 直接跳过（policy 输出下一 key step 的 action） → 高分 segment 密集 refine；Action Relabeling 机制将 skip 段的 BC target 替换为下一 key segment 入口的 action。
- **与 TRE 的关联：** 动作变化率 = TRE proxy 的直接操作化；skip segments = 结构性数据变换的经验验证；有力支撑"数据量 ≠ 样本效率"的核心主张。

#### DEEP_READ #2｜2605.13757｜FrameSkip: Learning from Fewer but More Informative Frames in VLA Training
- **年份：** 2026-05-13
- **一句话推荐理由：** 在 VLA 训练中将帧选择显式框架化为基于动作变化的 task-relevance 打分问题，明确指出"密集监督是次优的，因为操作关键转换（接触/抓取/对齐）只在轨迹中稀疏出现"——直接呼应 TRE 的核心假设。
- **核心方法：** 联合使用（1）动作变化分 +（2）视觉-动作一致性，过滤低信息量帧，选择高 TRE 帧用于训练。
- **与 TRE 的关联：** 首次将 TRE proxy 逻辑系统化应用于 VLA 框架选择；是迄今最直接的 TRE-adjacent 工作；与 SkiP 形成"帧级 + 段级"双重验证。

### SKIM_ONLY 候选（6 篇，相关但非核心）
| arXiv ID | 标题 | 一句话关键词 |
|---|---|---|
| 2605.16154 | Learn Where Outcomes Diverge (Probabilistic Chunk Masking) | GRPO 中优势方差驱动学习信号；零方差阶段无学习贡献 |
| 2605.15836 | GAP: Geometric Anchor Pre-training | 冻结 VFM 的 task-irrelevant 捷径问题；几何锚点预训练 |
| 2605.15944 | FocalPolicy | 频域优化 chunking；chunk 间一致性；推理质量 |
| 2605.15705 | Feedback World Model | 执行反馈纠正世界模型 OOD 误差 |
| 2605.15725 | DiLA: Disentangled Latent Action | 潜动作抽象与生成保真度的解缠 trade-off |
| 2605.15971 | OHP-RL: Human Preference Guidance | 人类干预比动作克隆信号更丰富 |

### 竞品对照提醒
**Level 1 竞品（含本次新增）：**
- **SkiP (2605.15536)** ← 🆕 新增 DEEP_READ
- **FrameSkip (2605.13757)** ← 🆕 升级为 DEEP_READ（原来 2026-05-13 triage 为 SKIM_ONLY）
- NoiseGate (2605.07794) — Level1（信息门控机制）
- ACA (2605.07381) — Level1（Diversity Trap）
- GAP (2605.15836) — SKIM_ONLY（几何锚点预训练）
- Probabilistic Chunk Masking (2605.16154) — SKIM_ONLY（优势方差计算）

**Level 2 竞品：**
- ADO (2410.11820) — 无机器人 follow-up
- Self-Play Learnable Information Gain (2603.02218) — 无直接 follow-up

**Epiplexity 原始论文 (2601.03220) 后续：** 无新直接 follow-up。但今日两篇 DEEP_READ 的 action-variation scoring 与 epiplexity 的 task-relevant information 核心概念形成隐性共振。

### 趋势信号
今天最值得注意的信号：SkiP 和 FrameSkip 独立发现了同一个底层规律——"动作变化率 = 任务相关度"——这说明 TRE 的核心假设已经开始被社区自发收敛。这是利好信号，说明 TRE 方向的原创性正在通过独立工作被验证。

### 下一步建议
1. 对 SkiP 和 FrameSkip 进行 deep analysis，提取可复用的 TRE proxy 设计原则
2. 将 FrameSkip 从 SKIM_ONLY 升级为 DEEP_READ 的决策值得记录——说明原有 triage 框架存在漏报风险
3. 追踪两条 DEEP_READ 是否引入了共同的技术根源（action variation scoring）
