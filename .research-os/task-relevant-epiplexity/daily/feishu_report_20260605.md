## 🔔 每日论文更新 — 2026-06-05
项目：task-relevant-epiplexity

### 研究背景
Task-Relevant Epiplexity (TRE)：在计算受限机器人学习中，用 TRE proxy 替代原始数据量，作为训练信号质量的代理，解释成功率与样本效率。

### 核心主张
不是「计算了真正的 epiplexity」，而是「提出并验证一个 TRE proxy，证明它在小模型/低算力/强 OOD 机器人策略学习中，比数据量本身更能解释成功率」。

### 🆕 新论文（22 篇候选，10 DEEP_READ，6 SKIM_ONLY，6 REJECT — 全部去重后确认全新）

#### DEEP_READ（10 篇 — 全部与 TRE 核心强相关）

- **2605.25889 — Capability and Robustness Cannot Both Be Free: An Information-Theoretic Bound for Vision-Language-Action Models** (Jianwei Tai, arXiv cs.CR/cs.LG, v1 2026-05-25)  
  今日最强 TRE 匹配：基于 Data Processing Inequality 给出 VLA 能力-鲁棒性上界（capability I(A\*;A_π) + robustness I(A\_π;Ã\_π)-I(A\_π;δ) ≤ H(A\*) + I(X;X̃)）。在 308 个 cell 上零违反；跨 OpenVLA / OpenVLA-OFT / **SmolVLA** 的 144 个 cross-architecture cell 上验证可测性不等式；导出三种 label-free 诊断。  
  **TRE 价值**：直接给出"任务熵 + 对抗信道容量"作为预算的形式化表达，且覆盖 TRE 项目最关心的 SmolVLA / OpenVLA-OFT / OpenVLA 子集。

- **2606.02735 — See Less, Specify More: Visual Evidence Budgets for Generalizable VLAs** (Yueh-Hua Wu et al., arXiv cs.RO)  
  显式引入 *visual evidence budget*：训练 VLA 执行器只使用 task-sufficient evidence 而非 unconstrained visual context；粗粒度指令重写为子任务级指导。在 8 个真实机器人任务上把 pi0.5 子任务成功率从 54.2% 拉到 79.0%。  
  **TRE 价值**：把"任务相关信息分配"作为可设计变量；最接近 TRE 的操作化机制。

- **2606.03598 — PHASER: Phase-Aware and Semantic Experience Replay for Vision-Language-Action Models** (Shaoguang Wang et al., arXiv cs.RO)  
  指出 uniform ER 在 VLA 持续学习中的"phase starvation"问题；提出 phase-centric 容量分配 + 多模态干扰路由 + Auto-PC 自动切点检测。比匹配预算 ER 最多 +31% ASR，LIBERO-Goal CL 上 87.8% final ASR。  
  **TRE 价值**：replay buffer 层面的 TRE 密度 proxy。

- **2603.07875 — Choose What to Observe: Task-Aware Semantic-Geometric Representations for Visuomotor Policy** (Haoran Ding, Liang Ma, ..., Yoshihiko Nakamura, arXiv cs.RO)  
  用 SAM3 把 task-relevant 实体抠出并重绘到固定背景（L0），可选叠加 monocular depth（L1）。在 RoboMimic / ManiSkill YCB / RLBench / 真实 Franka 上跨 Flow Matching Policy 和 **SmolVLA** 保持 ID 性能、显著提升 OOD 鲁棒性。  
  **TRE 价值**：把"task-relevant observation"做成 per-frame 闸门；最干净的"任务相关结构"操作化。

- **2605.12084 — Learning What Matters: Adaptive Information-Theoretic Objectives for Robot Exploration** (Youwei Yu, Jionghao Wang, ..., Lantao Liu, arXiv cs.RO)  
  自适应、可学习的信息论探索目标，聚焦 task-relevant、可被观察者抽取的信息。  
  **TRE 价值**：和原始 epiplexity 论文同根：把"可被计算受限观察者学到什么"作为目标。

- **2603.19233 — Not All Features Are Created Equal: A Mechanistic Study of Vision-Language-Action Models** (Bryce Grant, Xijia Zhao, Peng Wang, ICLR 2026 MI Workshop / arXiv cs.RO)  
  对 6 个 VLA（80M–7B）在 394,000+ rollout episode 上用 activation injection / SAE / linear probe 系统区分 task-relevant vs spurious feature。  
  **TRE 价值**：为 TRE proxy 设计提供结构化 instrument 工具。

- **2606.03188 — GeoSem-WAM: Geometry- and Semantic-Aware World Action Models** (Fulong Ma et al., arXiv cs.RO)  
  WAM 引入未来几何 + 语义两个辅助预测分支，联合学在统一 latent；测试时不做 rollout。  
  **TRE 价值**：几何 / 语义分支就是 latent 级别的"task-relevant 结构"分解。

- **2606.03240 — GeoAlign: Beyond Semantics with State-Guided Spatial Alignment in VLA Models** (Chen et al., arXiv cs.RO)  
  RGB 几何后训练 → GEP 特征 → 由 proprioception 查表生成 phase-dependent 几何 token。LIBERO 99.0% / SimplerEnv 85.3% / 8 个 ALOHA 真实任务 78.8%。  
  **TRE 价值**：phase-dependent 几何 token 正是"小而任务相关"的控制信号。

- **2606.03134 — How Visible Are Silent Manipulation Failures? An Observability Study of False-Success Detection in Simulated Robot Episodes** (Aarav Bedi, UC Berkeley, arXiv cs.RO)  
  在 ALOHA 双臂任务里系统比较 proprioception-only vs vision detector 能多大程度推翻"假成功"标签；cube transfer 仅 proprioception 即可几乎全部恢复，peg insertion 需视觉补足。  
  **TRE 价值**：channel-level 观察性诊断 = TRE proxy 的 instrument 孪生。

- **2606.02636 — Too Much of a Good Thing: When sim2real Efforts Impede Policy Learning (And What to Do About It)** (Bharath Masetty et al., arXiv cs.RO)  
  论证 sim2real 注意力过度集中导致 simulator lock-in 与较差 policy exploration；提出 sim2sim2real，只以机器人运动学为设计约束。  
  **TRE 价值**：典型反例：更多 sim2real 注意力 ≠ 更多 task-relevant 结构，是 TRE 数据分配论证的有力警示。

#### SKIM_ONLY（6 篇 — 机器人效率 / 小模型 VLA 方向相关但非核心）
- 2606.02745 — SeeTraceAct: Visibility-Aware Latent Planning from Cross-Embodiment Demo Videos
- 2606.03335 — DGPO: GPU-Parallel Multi-Task RL with Demo-Guided Policy Optimization (MT-Libero)
- 2606.03392 — OpenEAI-Platform: 6+1-DoF Arm + OpenEAI-VLA (Qwen3-VL-4B)
- 2606.03127 — TTT-VLA: Test-Time Latent Prompt Optimization for VLA
- 2605.30660 — BOKBO: Calibrated Abstention for VLA Policies via Conformal Prediction
- 2606.03385 — GTP-FA: Grasp-Then-Plan with Failure Attribution

#### REJECT（6 篇 — 跟机器人 TRE 主题不直接相关）
- 2606.03252 — AirDreamer: Generalist Drone Navigation with World Models
- 2606.02551 — Towards an Affordance Foundation Model
- 2606.03177 — ConTrack: Constrained Hand Motion Tracking
- 2606.03551 — NVIDIA Isaac Sim: GPU-Accelerated Simulation Survey
- 2606.03682 — GN-Matrix / GN-BAE: Unified VLN Paradigm
- 2605.30581 — Industrial Visual Sim-to-Real Review (Prior Availability)

### 🔍 实际执行 query
- [line_1_epiplexity_robot / arxiv_search / executed] `ti:'epiplexity'`（all-time）→ 命中 2601.03220 v2 (原始 epiplexity)、2602.05463 (Thermodynamic Epiplexity per Joule)、2605.11554 (controlled counterexample to proxy OOD ranking)
- [line_1_epiplexity_robot / arxiv_search / executed] `ti:'task-relevant epiplexity'` → 1 result，2605.11554
- [line_2_sample_efficiency_low_compute / arxiv_search / executed] `Capability+Robustness+Bound+Vision+Language+Action` → 2605.25889
- [line_2_sample_efficiency_low_compute / arxiv_search / executed] `Choose+What+to+Observe+Task-Aware+visuomotor` → 2603.07875
- [line_2_sample_efficiency_low_compute / arxiv_search / executed] `Learning+What+Matters+robot+exploration` → 2605.12084
- [line_3_small_model_efficiency / arxiv_search / executed] `SmolVLA / VLA / OpenVLA-OFT title scan` → 命中 2606.02735 S2、2606.03127 TTT-VLA、2606.03240 GeoAlign、2605.30660 BOKBO
- [line_3_small_model_efficiency / arxiv_search / executed] `Mechanistic+Study+Created+Equal+vision+language` → 2603.19233
- [line_4_key_teams_latest / arxiv_listing / executed] `arxiv.org/list/cs.RO/2026-06`（skips 0+50+100+150）→ 150 篇扫描
- [line_4_key_teams_latest / openreview / executed] `api2.openreview.net epiplexity / See Less Specify More` → 无结果（这些 arXiv 预印本尚未有 OpenReview 记录）
- [venue_first / arxiv_listing / executed] `arxiv.org/list/cs.RO/2026-05?skip=1100-1167`（5 月底提交列表）→ 命中 BOKBO 2605.30660、Industrial Sim2Real Review 2605.30581、Probing Collision Grounding 2605.31196 等

### 分诊统计
- DEEP_READ: **10**（其中 2605.25889 是当周最强 TRE 匹配）
- SKIM_ONLY: 6
- REJECT: 6
- 精确去重：调用 `.research-os/bimanual-microassembly-phd/code/filter_known_papers.py`；22 条均为 genuinely new。

### Knowledge Graph Builder
- 新增节点：Papers 10 / Methods 11 / Problems 6 / Edges 23 / TRE connections 10
- 当前图谱：Papers 29 / Methods 53 / Problems 60 / Edges 129 / TRE connections 29
- 最有价值图谱增量：
  - **2605.25889** 新建 `DPI Capability-Robustness Bound` 方法节点 + 两种 problem 节点（Adversarial Robustness of VLA、Cross-Architecture VLA Comparison），并把 Capability-Robustness Bound 与原始 epiplexity 论文（2601.03220）建立 `extends` 关系 — 这是图谱中第一条"延伸原 epiplexity 论文"的有向边。
  - **2606.02735** + **2603.07875** + **2606.03240** 形成"task-relevant observation 闸门"支线。
  - **2606.03598** + **2606.03134** 形成"replay / label instrumentation"支线。
  - 今日新增 problem 节点 `Task-Relevant Epiplexity (TRE) Proxy`，10 个 DEEP_READ 全部连接为 `informs` 边。

### 竞品对照提醒
Level 1：CIVIL / AutoFocus-IL / OREO / CAGE（LSIP 项目）；ADO / Self-Play Learnable Information Gain（TRE 项目）。
- 今日未发现 ADO（arXiv:2410.11820，Yiding Jiang 等，2024）或 Self-Play Learnable Information Gain（arXiv:2603.02218）的直接后续论文。
- 今日 TRE 三个最危险逼近者（已纳入 DEEP_READ 跟踪）：
  - **2605.25889 Capability & Robustness Bound**：从信息论上界角度同时量化 capability 和 robustness，覆盖 SmolVLA / OpenVLA-OFT / OpenVLA，导出 label-free 诊断。  
  - **2603.07875 Choose What to Observe**：用 SAM3 + canonical repaint 把 task-relevant observation 做成可部署模块。  
  - **2606.02735 See Less, Specify More**：用 visual evidence budget 把"任务相关信息"作为可调节预算。

### 明日建议方向
- 把 **2605.25889 (DPI Bound)**、**2603.07875 (Choose What to Observe)**、**2606.02735 (Visual Evidence Budgets)** 列入 deep-analysis 队列，比较它们如何度量"task-relevant 可学信息"——它们各自的 proxy 形式能直接改造为 TRE proxy 候选。
- 继续追踪 ADO（arXiv:2410.11820）的下游工作（数据选择 + scaling laws），以及 Self-Play LIG（2603.02218）的 follow-up。

### ⚠️ 运行注意
- arXiv API 今日被强速率限制（>30 min cooldown observed），首次 query 之外基本不可用；改走 arXiv listing 扫描 + arXiv search（HTML）+ 单条 arXiv abstract 抓取。
- Brave API web_search 在本环境仍未配置（"missing_brave_api_key"），Google 浏览器搜索仍触发 CAPTCHA。
- OpenReview API 对这批新预印本尚无 venue 记录；按 arXiv-first cycle 处理。
- `memory_search` 因 embedding provider 404 不可用；本次上下文全部来自文件系统 + pipeline-state.json + 上一轮 daily report。
- 浏览器资源：今日全部使用 web_fetch（无状态 GET），未打开任何持久化浏览器标签；`tabs_after` 理想为 0。

### browser_resource_report
- cleanup_status: web_fetch 只读 / 静态；无 Playwright 浏览器 / OpenClaw 浏览器参与；`tabs_after` 理想为 0
- tabs_closed: 0（未开启任何持久化标签）
- tabs_after: 0（无任何任务相关 tab）
- reused_existing_tabs: True（未使用浏览器）
- leaked_tabs_detected: False
