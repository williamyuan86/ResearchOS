## 🔔 每日论文更新 — 2026-05-26
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

### 📊 本次扫描概况
- arXiv cs.RO 新feed扫描：~28篇（5月21日提交）
- Brave多路搜索：8条查询
- 总候选：16篇（均确认为全新，去重后）
- DEEP_READ：0篇 | SKIM_ONLY：16篇

---

### 🆕 候选论文（16篇，全部 SKIM_ONLY）

按相关度分层整理：

#### 🔴 最高相关 — 计算预算作为显式设计维度

**arXiv:2605.23128** | π₀-EqM: Equilibrium Matching for Closed-Loop VLA Control
- 作者：Huanming Liu et al.
- 摘要：π₀-EqM用Equilibrium Matching decoder替代flow-matching expert。发现inference深度与成功的非单调关系——stationarity-executability gap。指出"inference深度是策略设计的一部分"，引入基于能量的VLA视角。
- 推荐理由：**直接相关**。Inference步数 = 计算预算，π₀-EqM将计算深度作为显式设计维度，与TRE核心主张高度一致。
- 链接：https://arxiv.org/abs/2605.23128

**arXiv:2605.22896** | Agentic-VLA: Efficient Online Adaptation for VLAs
- 作者：Zaixi Zhang et al.
- 摘要：Agentic-VLA通过(1)Adaptive Reward Synthesis动态生成奖励，(2)Language-Guided Exploration引导探索，(3)Experience Memory存储任务相关策略权重用于warm-start。LIBERO: +12.3%长时域任务，+28.5% 1-shot学习，2.4x收敛加速。
- 推荐理由：**直接相关**。Experience Memory warm-start = 数据质量作为样本效率来源；2.4x收敛速度是计算受限下的关键指标；在线适应处理分布偏移。
- 链接：https://arxiv.org/abs/2605.22896

**arXiv:2605.23733** | Any2Any: Efficient Cross-Embodiment Transfer for Humanoid WBT
- 作者：Ming Yang et al.
- 摘要：Any2Any用kinematic alignment + PEFT将Unitree G1的WBT specialist迁移到LimX Oli/Luna。**仅用1% compute和数据**即完成跨 embodiment迁移。
- 推荐理由：**最强"1%算力"证据**。1% compute/data → 跨平台迁移成功，直接支持TRE核心主张（不是数据量，而是数据中的可迁移结构）。
- 链接：https://arxiv.org/abs/2605.23733

#### 🟠 高相关 — 数据质量/效率结构性方法

**arXiv:2605.23477** | SMoDP: Semantically Structured MoE Diffusion Policy (RSS 2026)
- 作者：Chengyu Deng et al.
- 摘要：VLM-supervised skill predictor基于语义任务结构路由action chunks到专用expert。Inter-modal + Intra-modal对比对齐。RSS 2026。
- 推荐理由：**RSS 2026**。语义结构化MoE = VLM识别任务相关结构作为expert routing依据，参数效率高。
- 链接：https://arxiv.org/abs/2605.23477

**arXiv:2605.23847** | Instrumentation for Imitation Learning (ICRA 2026)
- 作者：Remko Proesmans et al.
- 摘要：在物体上集成传感器提供关键状态信息。带instrumentation的policy比vision-only高14-25%pt。Black-box IL自动学会优先instrumentation信号。Instrumented expert的rollout可蒸馏为student vision-only policy。
- 推荐理由：**ICRA 2026**。Instrumentation = 高质量状态信号，替代raw vision；蒸馏pipeline展示了数据质量提升可直接迁移；14-25%的提升规模说明数据质量差异的影响幅度。
- 链接：https://arxiv.org/abs/2605.23847

**arXiv:2605.23856** | JOPAT: Point Tracking Improves World Action Models
- 作者：Jiarui Guan et al.
- 摘要：JOPAT预测latent visual observations + 2D point tracks + actions联合建模。Point tracks提供对遮挡/off-screen motion鲁棒的motion结构。长时域+遮挡任务提升最大。
- 推荐理由：Task-irrelevant visual variation vs task-relevant motion structure = **TRE的核心区分**。Point tracks作为task-relevant结构proxy。
- 链接：https://arxiv.org/abs/2605.23856

**arXiv:2605.23762** | DDR: Direct Dynamic Retargeting for Humanoid IL from Videos
- 作者：Constant Roux et al.
- 摘要：单阶段物理可行retargeting，绕过geometric bias。用MPC直接优化接触序列和物理可行性。
- 推荐理由：Geometric bias = retargeting中的信息损失；DDR绕过了这个信息压缩步骤，直接保留数据中的物理结构。这是数据质量/保留的核心例子。
- 链接：https://arxiv.org/abs/2605.23762

**arXiv:2605.23257** | IDEA: Cross-Domain Bridging for Online VLN (ICML 2026)
- 作者：Zixuan Hu et al.
- 摘要：IDEA用Fisher-guided weighting + 动态asset library + cross-domain bridge via convex hull of historical knowledge。Training-free TTA via asset sharing。
- 推荐理由：Fisher-guided weighting = 信息论基础上的知识迁移优先级；ICML 2026；与TRE的数据结构度量思路接近。
- 链接：https://arxiv.org/abs/2605.23257

#### 🟡 中等相关 — 效率方法论

**arXiv:2605.22882** | GEM-4D: Geometry-Enhanced Video World Models
- 作者：Kaichen Zhou et al.
- 摘要：GEM-4D用4D correspondence supervision增强视频生成，实现61%→81% real-world manipulation success。
- 推荐理由：Correspondence = task-relevant geometry structure。20%提升来自geometry grounding。
- 链接：https://arxiv.org/abs/2605.22882

**arXiv:2605.23583** | How Many Training Samples for ANN-based IK Solutions
- 作者：Dongwon Lim et al.
- 摘要：训练数据超过125个样本后ANN IK精度不再提升。提供了数据效率的实际边界。
- 推荐理由：Empirical数据效率边界，直接测量数据量与精度关系。与TRE数据饱和曲线测量思想一致。
- 链接：https://arxiv.org/abs/2605.23583

**arXiv:2605.23098** | UfM*: Uncertainty from Motion* for Efficient Depth Estimation
- 作者：Soumya Sudhakar et al.
- 摘要：UfM*用Gaussian mixture高效测量多视角不一致性。63 mJ/图，30 FPS on Arm Cortex-A76。24-28% ECE提升，仅3% energy。
- 推荐理由：**最强资源效率数字**：63 mJ、0.02% memory、3% energy。与TRE计算受限机器人学习高度一致。
- 链接：https://arxiv.org/abs/2605.23098

**arXiv:2605.23341** | Sparse Compositional Flow Matching
- 作者：Yan Tang et al.
- 摘要：Motion-primitive dictionary learning + sparse compositional flow matching。ADE提升19.2%，FDE提升21.0%。
- 推荐理由：Compositional latent structure = 数据中的可复用单元。与TRE"从轨迹中提取可复用结构"核心主张一致。
- 链接：https://arxiv.org/abs/2605.23341

**arXiv:2605.22894** | SCRIPT: Scalable Diffusion Policy with Multi-stage Training
- 作者：Multiple authors
- 摘要：JAST-DiT + RLHR (Hybrid Rewards post-training)。多阶段训练 + 规模化研究在MotionMillion数据集上。
- 推荐理由：多阶段训练逐步提高数据利用率；RLHR with hybrid rewards = 样本效率优化机制。
- 链接：https://arxiv.org/abs/2605.22894

**arXiv:2605.22272** | Imagine2Real: Zero-shot HOI via Video Generative Priors
- 作者：Jiahe Chen et al.
- 摘要：4D point trajectories作为unified representation，Keypoints Tracker绕过retargeting。Zero-shot物理部署 via progressive training。
- 推荐理由：4D point作为task-relevant结构；绕过retargeting = 减少数据pipeline中的信息损失；zero-shot = 最小数据依赖。
- 链接：https://arxiv.org/abs/2605.22272

**arXiv:2605.22986** | Robots That Know What to Ask
- 作者：Nick Walker et al.
- 摘要：主动检测reward underspecification并请求corrective demonstrations。Explanation-guided queries减少reward ambiguity。
- 推荐理由：主动识别数据缺口并定向补充 → 数据质量的主动测量机制。与TRE"数据质量决定学习成败"思路相关。
- 链接：https://arxiv.org/abs/2605.22986

**arXiv:2605.16087** | Trustworthy & Explainable AI for Perception (IEEE ITSC 2026)
- 作者：Till Beemelmanns et al.
- 摘要：Attention-based explanation + calibrated uncertainty for perception in autonomous driving。
- 推荐理由：Attention可解释性 = task-relevant feature identification。与TRE proxy验证方法相关。
- 链接：https://arxiv.org/abs/2605.16087

---

### 竞品对照提醒
**Level 1（CIVIL/AutoFocus-IL/OREO/CAGE — LSIP项目）：** 本次未发现相关新工作。

**Level 2（ADO/Self-Play Learnable Information Gain — TRE项目）：** 
- arXiv:2605.23257 (IDEA/ICML 2026) — Fisher-guided weighting，思路与Self-Play LIG最接近，但应用于VLN而非机器人操控
- arXiv:2605.22896 (Agentic-VLA) — Adaptive Reward Synthesis，与ADO的自适应数据优化方向相关

**SmolVLA / LightDP / OpenVLA-OFT：** 本次未发现相关新工作（相关方向有RSS 2026 SMoDP）。

---

### 关键发现
本次扫描**未发现DEEP_READ论文**，但有3篇最高相关论文（π₀-EqM、Agentic-VLA、Any2Any）直接触及TRE的计算预算设计维度：

1. **Any2Any的"1%算力"claim** 是目前最强的小算力跨平台学习证据
2. **π₀-EqM的stationarity-executability gap** 提出"inference深度是策略设计一部分"，与TRE计算预算proxy直接对应
3. **Agentic-VLA的2.4x收敛** 和Experience Memory是数据质量驱动的样本效率的直接证据

未发现 Epiplexity (arXiv:2601.03220)、ADO (arXiv:2410.11820)、Self-Play LIG (arXiv:2603.02218) 的直接后续工作。