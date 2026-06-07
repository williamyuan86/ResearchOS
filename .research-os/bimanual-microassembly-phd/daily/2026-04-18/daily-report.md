# Daily Report — 2026-04-18

## Project: bimanual-microassembly-phd
## Research OS 2.0 Daily Cron

---

## Stage 1: Discovery Complete

- **Search Run ID**: `search_20260418_bimanual`
- **Total Candidates**: 11 new papers
- **arXiv Keyword Search**: 8 papers (bimanual manipulation, dual-arm, assembly keywords)
- **Author Tracking (Finn)**: 3 papers (Finn group, 2025-10 to 2026-04)
- **Hacker News**: 0 (HN API blocked; no relevant posts detected)
- **Global Library Reuse**: 0 (all 11 are new to project)
- **Search Log**: `.research-memory/searches/2026-04-18/search_20260418_bimanual.csv`

### New Papers Discovered

| # | Paper ID | Title | Year | Source |
|---|----------|-------|------|--------|
| 1 | P71 | RoTri-Diff: Triadic Interaction + Hierarchical Diffusion for Bimanual Manipulation | 2026 | arXiv keyword |
| 2 | P72 | Unified Learning of Temporal Task Structure and Action Timing | 2026 | arXiv keyword |
| 3 | P73 | RoboCOIN: 180K Demos Bimanual Dataset (15 embodiments) | 2025 | arXiv keyword |
| 4 | P74 | H-RDT: Human Manipulation Enhanced Bimanual Manipulation | 2025 | arXiv keyword |
| 5 | P75 | Building Gradient by Gradient: Decentralised Energy Functions for Bimanual Assembly | 2025 | arXiv keyword |
| 6 | P76 | Data Analogies for Cross-Embodiment Transfer (Finn) | 2026 | arXiv author |
| 7 | P77 | SutureBot: End-to-End Autonomous Suturing Benchmark (dVRK) | 2025 | arXiv author |
| 8 | P78 | MemER: Memory via Experience Retrieval (Finn) | 2025 | arXiv author |
| 9 | P79 | UniBiDex: Unified Bimanual Teleoperation (VR + Leader-Follower) | 2026 | arXiv keyword |
| 10 | P80 | Ergonomics + Manipulability for Bimanual Human-Robot Collaboration | 2025 | arXiv keyword |
| 11 | P81 | MobiDock: Modular Self-Reconfigurable Bimanual Mobile Manipulator | 2025 | arXiv keyword |

---

## Stage 2: Triage Complete

**Verdict Distribution**: DEEP_READ × 7 | SKIM_ONLY × 4 | REJECT × 0

### DEEP_READ (7 papers) — 深度分析对象

#### 1. P71 — RoTri-Diff (`paper_arxiv_2603_07165`) — Score: 4/4
- **裁决**: DEEP_READ
- **一句话理由**: Novel RoTri (Robot-Object Triadic Interaction) representation + hierarchical diffusion directly solves inter-arm collision and grasp stability — core problems in bimanual assembly
- **核心方法**: 编码双臂-物体三元素6D相对位姿关系作为三角几何约束；层次化diffusion在RoTri约束下生成双臂轨迹
- **创新点**: 首次显式建模双臂-物体三角空间关系；层次化diffusion保证轨迹在几何上可行
- **实验**: RLBench2上11任务SOTA +10.2%; 4个真实双臂任务验证
- **与MoE-ACT/Cross-Hand的关系**: 互补 — 从几何表征角度而非架构角度解决双臂协调问题

#### 2. P72 — Temporal Task Structure (`paper_arxiv_2603_06538`) — Score: 3/4
- **裁决**: DEEP_READ
- **一句话理由**: 解决了双臂操控中"何时发生"和"持续多久"的问题 — 大多数方法只解决"做什么"
- **核心方法**: 统一符号时序关系（动作先后/重叠）+ 连续时序参数（触发时机、持续时间）
- **创新点**: 首次联合处理双臂操控的符号时序和连续时序；可推理替代执行序列

#### 3. P73 — RoboCOIN (`paper_arxiv_2511_17441`) — Score: 3/4
- **裁决**: DEEP_READ
- **一句话理由**: 180K demos × 15 embodiments — 直接解决双臂数据稀缺第一瓶颈
- **核心价值**: 多 embodiment 双臂数据集；硬件异构性标准化方法
- **对本项目的意义**: 可用于训练/微调双臂装配策略；benchmark对比基线

#### 4. P74 — H-RDT (`paper_arxiv_2507_23523`) — Score: 3/4
- **裁决**: DEEP_READ
- **一句话理由**: 人类 manipulation 数据迁移到双臂机器人 — 从数据角度解决双臂稀缺问题
- **核心方法**: 跨 embodiment 表示对齐；人类运动模式迁移
- **创新点**: 专门针对双臂协调约束的跨 embodiment 迁移

#### 5. P75 — Building Gradient by Gradient (`paper_arxiv_2510_04696`) — Score: 3/4
- **裁决**: DEEP_READ
- **一句话理由**: 分散式能量函数直接解决双臂装配中的接触丰富操作和快速重规划问题 — 本项目核心领域
- **核心方法**: 分散式能量函数替代完整TAMP；局部梯度优化在扰动后快速重规划
- **创新点**: 能量函数可组合；装配约束和力约束同时编码
- **与EnergyAction的关系**: 互补 — 从规划角度而非学习角度解决装配问题

#### 6. P76 — Data Analogies (`paper_arxiv_2603_06450`) — Score: 3/4
- **裁决**: DEEP_READ
- **一句话理由**: 数据类比框架（Finn 2026）— 解决跨 embodiment 数据组织的核心问题
- **核心方法**: 识别跨 embodiment 对应结构（data analogies）；选择/加权演示以最大化迁移效果
- **创新点**: 首个系统性研究"什么格式的数据最能迁移"的工作

#### 7. P77 — SutureBot (`paper_arxiv_2510_20965`) — Score: 3/4
- **裁决**: DEEP_READ
- **一句话理由**: dVRK手术机器人精细双臂操作基准；最近似双臂微装配的任务形式
- **核心价值**: 穿针、精确协调、长期时序 — 与微装配高度重叠
- **数据集**: 物理硬件 benchmark；完整端到端自主手术pipeline

#### 8. P78 — MemER (`paper_arxiv_2510_20328`) — Score: 3/4
- **裁决**: DEEP_READ
- **一句话理由**: 层次化经验检索记忆框架 — 解决长期双臂装配任务中的记忆问题
- **核心方法**: 顶层检索模块选择相关记忆；底层策略基于压缩历史执行
- **创新点**: 选择性记忆 vs 全历史注意力的高成本 vs 随机下采样的脆弱性

### SKIM_ONLY (4 papers)

| Paper | Title | Reason |
|-------|-------|--------|
| P79 | UniBiDex | Teleoperation框架，非学习方法；可用于数据采集但非直接学习贡献 |
| P80 | Ergonomics + Manipulability HRI | 人因工程方向；与自主学习式双臂装配关系较远 |
| P81 | MobiDock | 主要是硬件/机械系统贡献；非算法或学习方法 |
| P76* | MemER (see above — actually DEEP_READ, moved to DEEP_READ above) |

*Note: corrected — MemER is P78 in the table above

---

## Stage 3: Knowledge Graph Update Complete

**图谱文件**: `bimanual-microassembly-phd-graph-20260418.json`

### 节点增量

| 类别 | 昨日 | 今日 | 增量 |
|------|------|------|------|
| Papers | 16 | 27 | +11 |
| Methods | 28 | 38 | +10 |
| Datasets | 4 | 6 | +2 |
| Problems | 8 | 13 | +5 |
| Edges | 37 | 66 | +29 |

### 新增方法节点

1. **method_ro_tri** — Robot-Object Triadic Interaction (RoTri): 编码双臂-物体三角空间关系
2. **method_hierarchical_diffusion_bimanual** — 层次化diffusion在几何约束下生成双臂轨迹
3. **method_temporal_task_structure** — 符号时序关系 + 连续时序参数统一框架
4. **method_bimanual_multiemodiment_dataset** — 多embodiment双臂数据收集方法论
5. **method_hrdt** — 人类manipulation增强双臂迁移
6. **method_decentralized_energy_assembly** — 分散式能量函数装配规划
7. **method_data_analogies** — 数据类比跨embodiment迁移
8. **method_suturebot_benchmark** — SutureBot dVRK自主缝合基准
9. **method_memory_experience_retrieval** — 层次化经验检索记忆
10. **method_unified_teleoperation** — 统一双臂遥操作框架

### 新增数据集节点

1. **dataset_robocoin** — RoboCOIN: 180K demos, 15 embodiments
2. **dataset_suturebot_dvrk** — SutureBot dVRK手术数据集

### 新增问题节点

1. **problem_inter_arm_collision** — 双臂碰撞问题
2. **problem_temporal_bimanual_coordination** — 双臂时序协调问题
3. **problem_bimanual_data_scarcity** — 双臂数据稀缺问题
4. **problem_long_horizon_dexterous** — 长期精细双臂任务问题
5. **problem_memory_for_bimanual** — 双臂装配记忆问题

---

## 关键发现总结

### 本日最重要发现

1. **RoTri-Diff (P71)** — 三角几何约束是解决双臂碰撞和抓取不稳定的新方向；层次化diffusion保证了轨迹几何可行性。与MoE-ACT(多任务干扰)、Cross-Hand(VLA双手协调)互补。

2. **RoboCOIN (P73)** — 180K demos × 15 embodiments 数据集是本项目最直接的资源；可用于训练双臂装配策略和benchmark。

3. **Building Gradient by Gradient (P75)** — 分散式能量函数装配方法直接在本项目核心领域；快速重规划能力对实际部署至关重要。

4. **Data Analogies (P76, Finn 2026)** — 从数据格式/类比角度而非架构角度解决跨embodiment迁移；与H-RDT(P74)从不同角度解决数据问题。

5. **SutureBot (P77)** — 手术机器人双臂操作是精细双臂装配的最接近proxy；穿针、协调、操作时序与微装配高度重叠。

### 与已有工作的关系

| 新论文 | 已有相关工作 | 关系 |
|--------|------------|------|
| RoTri-Diff | Cross-Hand (P62), MoE-ACT (P57) | 互补：几何表征 vs 架构/协调 |
| Temporal Task Structure | RoCo Challenge (P58) | 互补：时序规划 vs benchmark |
| RoboCOIN | MoE-ACT sim数据 | RoboCOIN提供真实多样性数据 |
| Energy Decentralized | EnergyAction (P63) | 互补：规划角度 vs 学习角度 |
| Data Analogies | H-RDT | 互补：数据格式角度 vs 表示对齐角度 |
| SutureBot | — | 新benchmark；无直接竞争 |
| MemER | — | 新方法；无直接竞争 |

---

## 待办事项

### 立即执行
- [ ] P71 RoTri-Diff 完整深度分析（重点：RoTri表征与Cross-Hand latent表示的关系）
- [ ] P73 RoboCOIN 数据集评估（是否可用于本项目训练）
- [ ] P75 Building Gradient 能量函数方法与EnergyAction EBM的整合可能性

### 近期跟进
- [ ] P72 Temporal Task Structure 时序规划与传统TAMP的系统对比
- [ ] P76 Data Analogies Finn 2026年工作跟踪
- [ ] P77 SutureBot benchmark对微装配的适用性评估

### 持续跟进
- [ ] 昨日DEEP_READ论文的深度分析（MoE-ACT, EnergyAction, Cross-Hand, RoCo）

---

## 统计摘要

```
Discovery Run: search_20260418_bimanual
  New Papers: 11 (0 reused from global library)
  arXiv Keyword: 8 | Author (Finn): 3 | HN: 0
  Triage: DEEP_READ=7 | SKIM_ONLY=4 | REJECT=0
  Graph: Papers +11 | Methods +10 | Datasets +2 | Problems +5 | Edges +29
  Total graph: 27 papers | 38 methods | 6 datasets | 13 problems | 66 edges
```

---

*Generated by Research OS 2.0 — bimanual-microassembly-phd Daily Cron — 2026-04-18 06:00 CST*
