## 🔔 每日论文更新 — 2026-06-02
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

### 🆕 新论文（14 篇，去重后确认全新）

**DEEP_READ：8 篇**

- **arXiv:2605.30383** | 2026 | Structured interactions improve distributed coordination beyond model scaling in a real-world multi-robot system
  - 推荐理由：Matches TRE framing unusually well: under matched hardware budgets, modular interaction structure improves physical multi-robot performance far more than doubling hidden size. Not a trajectory TRE proxy, but direct empirical evidence that reusable structure can dominate raw model scale.
- **arXiv:2605.30484** | 2026 | ELAN4D: Embodiment-Centric 4D Supervision for Vision-Language-Action Models via Plug-and-Play Adaptation
  - 推荐理由：Compact embodiment-centric 4D supervision derived at negligible preprocess cost improves VLA OOD robustness. Strong design analogue for a task-relevant, compute-cheap structural training signal.
- **arXiv:2605.30695** | 2026 | Primitive Subspaces Mediate Few-Shot Transfer in VLAs
  - 推荐理由：Primitive segmentation creates a causally necessary transferable hidden subspace and a 3x few-shot efficiency gap under matched training recipes. This is direct evidence that reusable task structure, not demonstration count alone, predicts transfer.
- **arXiv:2605.30671** | 2026 | WristCompass: Kinematic Coupling as a Learnable Visual Concept for Ego-Camera Orientation
  - 推荐理由：A compact 4D kinematic-coupling signal beats far larger scene representations and transfers zero-shot across datasets. Valuable example of an efficiently learnable, physically grounded TRE-like feature.
- **arXiv:2605.30795** | 2026 | Feat2Go: Visual Feature-Grounded Value Estimation for Embodied Reinforcement Learning
  - 推荐理由：Extracts semantic stages and continuous progress targets from visual features, then uses structural progress to improve OOD VLA RL. Close to task-relevant signal extraction and TRE-proxy construction.
- **arXiv:2605.30834** | 2026 | Hide-and-Seek in Trajectories: Discovering Failure Signals for VLA Runtime Monitoring
  - 推荐理由：Derives temporally localized failure signals from trajectory-level labels without step annotation. Directly useful for designing trajectory-level TRE estimators and testing whether local structural signals explain failure.
- **arXiv:2605.30957** | 2026 | RDGen: Demonstration Generation for High-Quality Robot Learning via Reinforcement Learning
  - 推荐理由：Compares RL-generated and human teleoperation demonstrations as supervisory signals; smoother RL rollouts yield better downstream VLA performance. A concrete test case for TRE: equal-ish data volume, different learnable structure quality.
- **arXiv:2605.31110** | 2026 | Building Generalization Into Behavior Generation Via Adaptive Compositions of Regularities
  - 推荐理由：Generalization emerges from adaptive composition of predictable regularities; ablations modulate which structures matter by informativeness. Conceptually close to the reusable-structure core of TRE, though demonstrated in simple simulation.

**SKIM_ONLY：6 篇**

- **arXiv:2605.31067** | Seeing Fast and Slow: Bimodal 3D Scene Graphs for Open-set Tasks — Switches between coarse and fine task-relevant scene graphs for runtime efficiency. Useful analogy for task-conditioned compute allocation, but not policy-learning data valuation.
- **arXiv:2605.31234** | HARP-VLA: Human-Robot Aligned Representation Learning for Vision-Language-Action Model — Aligns human and robot representations to use large-scale human video for VLA pretraining. Relevant to data utility and cross-embodiment transfer, but does not estimate task-relevant structural density.
- **arXiv:2605.31286** | DeMaVLA: A Vision-Language-Action Foundation Model for Generalizable Deformable Manipulation — Efficient pruned action expert plus selected demonstrations and corrective DAgger trajectories. Relevant efficiency baseline, not TRE proxy.
- **arXiv:2605.31460** | On-Device Robotic Planning: Eliminating Inference Redundancy for Efficient Decision-Making — Removes temporal inference redundancy for on-device planning. Strong low-compute systems baseline but outside training-data structure valuation.
- **arXiv:2605.31481** | Batched Differentiable Rigid Body Dynamics in PyTorch for GPU-Accelerated Robot Learning — GPU-accelerated differentiable rigid-body dynamics improves RL throughput. Compute-efficiency infrastructure, not a TRE proxy.
- **arXiv:2605.30313** | UniLab: A Heterogeneous Architecture for Robot RL Beyond GPU-Dominant Paradigms — Shows architecture-level end-to-end training-loop efficiency under fixed hardware. Useful compute-budget baseline, but not data structure valuation.

### 🔎 本轮检索与去重
- venue-first 浏览器查询：13 条；arXiv 补充查询：1 条。
- 每条核心搜索线均执行了至少 2 类查询（OpenReview / OpenReview forum / official proceedings 按相关性组合）。
- arXiv `cs.RO/new`：解析 91 条；筛选 14 条 TRE 相关候选。
- 精确去重：调用 `../bimanual-microassembly-phd/code/filter_known_papers.py`；14 条均为 genuinely new。
- 直接 epiplexity 后续：本轮未发现新增；继续追踪 2601.03220 / 2603.02218 / ADO 2410.11820。

### 实际执行的 venue-first query

**第一路：Epiplexity / task-relevant structure**
- `site:openreview.net "task-relevant information" robot data efficiency`
- `site:openreview.net "learnable information" robot manipulation`
- `site:proceedings.mlr.press "MDL" robot policy learning`
- `site:roboticsconference.org "data complexity" robot imitation learning`（无匹配）

**第二路：样本效率 / 数据筛选 / OOD**
- `site:openreview.net/forum?id= "data filtering" imitation learning robot`
- `site:openreview.net "OOD generalization" robot training data`
- `site:corl.org curriculum learning robot manipulation data selection`（无匹配）
- `site:proceedings.mlr.press "sample efficient" robot learning low compute`

**第三路：小模型 / 效率导向 VLA**
- `site:openreview.net "small model" robot learning efficient`
- `site:openreview.net/forum?id= "SmolVLA" OR "LightDP" robot efficiency`
- `site:proceedings.mlr.press robot foundation model efficiency training data`

**第四路：团队追踪**
- `site:openreview.net NVIDIA robot learning efficiency data`
- `site:proceedings.mlr.press Stanford Berkeley robot policy efficiency data`

**最新预印本补充**
- `https://arxiv.org/list/cs.RO/new`（补充与 arXiv ID 去重，不作为唯一入口）

### 🧭 对 TRE 的实质影响
- 最值得优先深读：**Primitive Subspaces (2605.30695)**、**Feat2Go (2605.30795)**、**RDGen (2605.30957)**、**ELAN4D (2605.30484)**。它们共同给出 TRE proxy 的可操作组件：可复用 primitive subspace、结构化 progress、demonstration quality、低成本 4D supervision。
- **Structured interactions (2605.30383)** 是 framing 强支撑：在 matched hardware budget 下，改结构比扩模型更有效。虽非 imitation-learning 数据度量论文，但可用于论证“结构优先于规模”。
- **Hide-and-Seek (2605.30834)** 提供 trajectory-level 标签下定位局部失败信号的方法，可借鉴为 TRE 的弱监督估计器。

### 竞品对照提醒
Level 1：CIVIL/AutoFocus-IL/OREO/CAGE（LSIP 项目）；ADO / Self-Play Learnable Information Gain（TRE 项目）
本轮未发现 ADO 或 Self-Play Learnable Information Gain 的直接新后续。与 TRE 最近的新增竞争簇是：primitive-aware transfer、structural progress reward、trajectory failure localization、high-quality demonstration generation。

### graph-store.json
- 已增量写入 8 篇 DEEP_READ 论文节点及对应 method/problem/edge。

### browser_resource_report
- `cleanup_status`: completed（已执行 web-pilot `cleanup` + `close`）
- `tabs_closed`: 1 个 TRE 任务页；并执行 web-pilot cleanup/close
- `tabs_after`: 0 个 TRE 任务页；未强制关闭归属不明的并发无关 Google 搜索页
- `reused_existing_tabs`: true（TRE 检索复用同一个已有 blank/search tab）
- `leaked_tabs_detected`: false
