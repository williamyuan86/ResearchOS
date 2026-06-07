## 🔔 每日论文更新 — 2026-06-03
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

### 🆕 新论文（17 篇，去重后确认全新）
- **DEEP_READ** — RoboDream: Compositional World Models for Scalable Robot Data Synthesis (arXiv cs.RO, arXiv:2606.02577)：Very close TRE test case: same motion/trajectory skeleton can be reborn into many contexts; directly probes whether task-relevant reusable structure rather than raw teleop volume drives sample efficiency.
- **DEEP_READ** — Intercepting the Future: Latent-Space Predictive World Model for Dynamic VLA Manipulation (arXiv cs.RO, arXiv:2606.02486)：Strong low-compute structural adapter: small task-salient predictive module dramatically improves frozen VLA under dynamic/OOD timing stress.
- **DEEP_READ** — Dynamics Are Learned, Not Told: Semi-Supervised Discovery of Latent Dynamics Geometries For Zero-Shot Policy Adaptation (ICML 2026 / arXiv cs.RO, arXiv:2606.02280)：Direct TRE proxy analogue: task-relevant latent geometry is tied to regret and OOD robustness without privileged parameters.
- **DEEP_READ** — World-Task Factorization for Robot Learning (arXiv cs.RO, arXiv:2606.02027)：One of today’s best conceptual matches: formalizes reusable world structure vs compact task learning, close to TRE’s learnable task-relevant structure framing.
- **DEEP_READ** — Set-Supervised Diffusion Policy: Learning Action-Chunking Diffusion through Corrections (arXiv cs.RO, arXiv:2606.01865)：Negative/corrective chunks expose high-information failure structure; useful for TRE proxy design around learnable signal quality, not raw successful-demo count.
- **DEEP_READ** — Learning Multi-Modal Trajectory Policies for Data-Efficient Robotic Manipulation (arXiv cs.RO, arXiv:2606.01047)：Data scarcity + modality interference is a concrete compute/data-bounded setting; routing stability is a structural-efficiency mechanism worth comparing against TRE.
- **DEEP_READ** — SKIP: Sparse Keyframe Interpolation Paradigm for Efficient Embodied World Models (arXiv cs.RO, arXiv:2606.00664)：Directly names sparse task-relevant events and compute-efficient generation; this is near-perfect evidence for TRE-style event density over raw frame count.
- **DEEP_READ** — PACE: Phase-Aware Chunk Execution for Robot Policies with Action Chunking (arXiv cs.RO, arXiv:2606.00537)：Phase-dependent kinematic structure extracted from predicted chunks is a compact task-relevant control signal; useful TRE feature family.
- **DEEP_READ** — Per-Group Error, Not Total MSE: Fine-Tuning Vision-Language-Action Models for 11-DoF Mobile Manipulation (ICRA 2026 Workshop / arXiv cs.RO, arXiv:2606.00253)：Important TRE measurement warning: aggregate loss/data metrics can be misleading; task-relevant decomposed errors better predict robot success, especially for small VLA.
- **DEEP_READ** — Beyond Task Success: Behavioral and Representational Diagnostics for WAM and VLA (arXiv cs.RO, arXiv:2606.01095)：Useful instrumentation paper for TRE: goes beyond success to detect behaviorally actionable future-oriented structure and runtime cost.

### SKIM_ONLY（7 篇）
- Position: Good Embodied Reward Models Need Bad Behavior Data (arXiv:2606.01036)：Relevant to data composition and failure information value, but position paper and reward-model focus make it secondary for TRE core.
- Make Your VLA More Robust Without More Data By Interleaving Motion Planning (arXiv:2606.00985)：Strong no-more-data robustness baseline, but it solves execution/planning rather than estimating training data structure.
- Training-Free Imitation Learning with Closed-Form Diffusion Policies (arXiv:2606.01238)：Highly relevant to low-compute imitation learning, but less directly about task-relevant data valuation.
- HOIST: Humanoid Optimization with Imitation and Sample-efficient Tuning for Manipulating Suspended Loads (arXiv:2606.00252)：Sample-efficient tuning baseline for humanoids, but not clearly a TRE/data-complexity method.
- Dexterity-BEV: Aligning 3D World and Actions for Generalizable Robot Policies Learning (arXiv:2606.02274)：Good VLA generalization baseline via 3D alignment, but not central to compute-bounded data valuation.
- WALL-WM: Carving World Action Modeling at the Event Joints (arXiv:2606.01955)：Potentially relevant event-structured world model, but abstract extraction was incomplete today; keep as skim until full text verified.
- Modeling Robotics Dataset Construction as an Artifact-Based Build Process (arXiv:2606.00162)：Useful dataset pipeline infrastructure for compute budgets, but not a TRE proxy paper.

### 🔍 实际执行 query
- [line_1_epiplexity_robot / openreview / executed] `site:openreview.net "epiplexity" robot learning compute-bounded`
- [line_1_epiplexity_robot / openreview_forum / executed] `site:openreview.net/forum?id= "MDL" robot policy learning`
- [line_1_epiplexity_robot / official_proceedings / attempted_blocked] `site:proceedings.mlr.press "task-relevant information" robot data efficiency`
- [line_2_sample_efficiency_low_compute / openreview / executed] `site:openreview.net "sample efficient" robot learning "low compute"`
- [line_2_sample_efficiency_low_compute / openreview_forum / executed] `site:openreview.net/forum?id= "data filtering" imitation learning robot`
- [line_2_sample_efficiency_low_compute / official_proceedings / planned_after_captcha_not_executed] `site:roboticsconference.org "OOD generalization" robot training data`
- [line_3_small_model_efficiency / openreview / planned_after_captcha_not_executed] `site:openreview.net "small model" robot learning efficient`
- [line_3_small_model_efficiency / openreview_forum / planned_after_captcha_not_executed] `site:openreview.net/forum?id= "SmolVLA" OR "LightDP" robot efficiency`
- [line_3_small_model_efficiency / official_proceedings / planned_after_captcha_not_executed] `site:papers.nips.cc "small model" robot learning efficient`
- [line_4_key_teams_latest / openreview / planned_after_captcha_not_executed] `site:openreview.net Physical Intelligence robot foundation model efficiency`
- [line_4_key_teams_latest / official_proceedings / attempted_navigation_mixup] `site:papers.nips.cc Stanford Berkeley robot learning efficient`
- [line_4_key_teams_latest / official_proceedings / planned_after_captcha_not_executed] `site:corl.org NVIDIA robot learning data efficiency`

### 分诊统计
- DEEP_READ: 10
- SKIM_ONLY: 7
- REJECT: 0
- 精确去重：调用 `.research-os/bimanual-microassembly-phd/code/filter_known_papers.py`；17 条均为 genuinely new。

### Knowledge Graph Builder
- 已写入 DEEP_READ 论文节点 10 个；图谱当前：Papers 19 / Methods 42 / Problems 46 / Edges 93 / TRE connections 19。
- 今日最有价值 TRE 图谱增量：SKIP（task-relevant keyframe / sparse event preservation）、World-Task Factorization（world/task structural disentanglement）、AHEAD（small saliency/predictive adapter）、Per-Group Error（proxy 设计反例：aggregate MSE 失真）。

### 竞品对照提醒
Level 1：CIVIL/AutoFocus-IL/OREO/CAGE（LSIP 项目）；ADO / Self-Play Learnable Information Gain（TRE 项目）。
- 今日没有发现 ADO / Self-Play LIG 的直接后续论文。
- **SKIP / Per-Group Error / World-Task Factorization** 对 TRE 最危险：它们分别从事件稀疏性、评估 proxy 分解、结构因子化三个角度逼近“任务相关结构比原始数据量更重要”的核心。

### browser_resource_report
- cleanup_status: web-pilot cleanup/close executed: both returned already_closed/no_active_session; OpenClaw TRE Google CAPTCHA/search tab closed manually after extraction
- tabs_closed: 1 TRE Google/CAPTCHA tab manually closed; web-pilot reported 0 because no active web-pilot session
- tabs_after: 1 non-TRE/user-or-other-task Google search page plus 1 Google cookie iframe remained in OpenClaw browser; no TRE-specific task tab intentionally retained
- reused_existing_tabs: True
- leaked_tabs_detected: False

### 运行注意
- Google 在后半段 venue-first 搜索触发 CAPTCHA；因此 line_3/line_4 的官方 proceedings 覆盖不完整。报告保留 `source_coverage_warning`，arXiv 只作为补充来源。
- `memory_search` 因 embedding provider 404 不可用；`web_search` 因 Brave API key 缺失不可用。
