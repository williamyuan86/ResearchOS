# Daily Discovery Report — 2026-04-25
# Project: bimanual-microassembly-phd
# 执行时间: 2026-04-25 06:00 GMT+8

## 执行摘要

今日由于网络限制（arXiv/Google Scholar/ Hacker News 均无法直接访问），通过 SearXNG 聚合搜索 + Baidu/Bing 抓取采集论文信号。识别出若干2026年新发表的相关论文和2024-2025高引论文。

---

## Step 1: Paper Discovery — 三路采集结果

### 路径1: 在线检索 (SearXNG + Baidu/Bing)

**搜索词**: "bimanual manipulation robotics arxiv"
- 通过 SearXNG 聚合引擎获取到部分结果
- 总相关结果: ~4,090条

**关键发现**:

| 论文 | arXiv ID | 来源日期 |
|------|----------|----------|
| BiCoord: A Bimanual Manipulation Benchmark towards Long-Horizon Spatial-Temporal Coordination | 2604.05831 | 2026-04-07 |
| Task-Aware Bimanual Affordance Prediction | 2604.08726 | 2026-04-09 |
| RDT-1B: A Diffusion Foundation Model for Bimanual Manipulation | 2410.07864 | 2024-10 |
| DA-VIL: Adaptive Dual-Arm Manipulation with Reinforcement Learning | 2410.19712 | 2024-10-25 |
| Learning Dual-Arm Push and Grasp Synergy in Dense Clutter | 2412.04052 | 2024-12-05 |

**补充搜索**: "deformable object manipulation robotics"
- 识别到 IROS 2025 衣物折叠新范式 (MetaFold)
- 李飞飞团队 Rapid Adaptation of Particle Dynamics (arxiv:2603.1824)

### 路径2: 顶级科学家追踪

**目标科学家**:
- Chelsea Finn (Stanford/Physical Intelligence)
- Sergey Levine (UC Berkeley)
- Pieter Abbeel (UC Berkeley/ Covariant)
- Jeff Clune (DeepMind) - 搜索被 Jeff Bezos 混淆
- NVIDIA Robotics Lab

**从昨日报告(2026-04-24)继承**:
- π0.7 (arXiv:2604.15483) — Physical Intelligence foundation model, Chelsea Finn + Sergey Levine, 2026-04-16发布
- MEM (arXiv:2603.03596) — Multi-Scale Embodied Memory for VLA

**注**: 由于网络限制，无法直接访问 arXiv 作者页面获取最新发表

### 路径3: Hacker News

**状态**: news.ycombinator.com 无法直接访问
**替代**: 通过 SearXNG 搜索相关技术讨论
- 未发现当日直接涉及 bimanual manipulation 的 HN 热帖

---

## 发现候选论文汇总

### 2026年新论文 (arXiv)

| ID | 论文标题 | 年份 | arXiv ID | 来源 | 相关性 |
|----|----------|------|----------|------|--------|
| N01 | BiCoord: A Bimanual Manipulation Benchmark towards Long-Horizon Spatial-Temporal Coordination | 2026 | 2604.05831 | arXiv, 2026-04-07 | ★★★★★ 基准测试 |
| N02 | Task-Aware Bimanual Affordance Prediction via ... | 2026 | 2604.08726 | arXiv, 2026-04-09 | ★★★★★ 感知预测 |
| N03 | π0.7: Physical Intelligence Foundation Model (从昨日报告继承) | 2026 | 2604.15483 | arXiv, 2026-04-16 | ★★★★★ VLA基础模型 |
| N04 | MEM: Multi-Scale Embodied Memory for VLA (从昨日报告继承) | 2026 | 2603.03596 | arXiv, 2026-03 | ★★★★ VLA记忆 |
| N05 | Learning Diverse Bimanual Dexterous Manipulation Skills from Human Demonstrations | 2026 | — | AAAI 2026 | ★★★★ 技能学习 |
| N06 | Bi-HIL: Bilateral Control-Based Multimodal Hierarchical Imitation Learning | 2026 | — | arXiv | ★★★★ 双边控制 |
| N07 | BiPreManip: Learning Affordance-Based Bimanual Preparatory Manipulation | 2026 | — | CVPR 2026 | ★★★★ 预备操作 |
| N08 | RoTri-Diff: Spatial Robot-Object Triadic Interaction-Guided Diffusion Model | 2026 | — | ICRA 2026 | ★★★★ 三联交互 |
| N09 | VLBiMan: Vision-Language Anchored One-Shot Enables Generalizable Bimanual Manipulation | 2026 | — | ICLR 2026 | ★★★★★ VLA泛化 |

### 2024-2025 高引论文

| ID | 论文标题 | 年份 | arXiv ID | 会议/期刊 | 引用数 | 相关性 |
|----|----------|------|----------|-----------|--------|--------|
| H01 | RDT-1B: A Diffusion Foundation Model for Bimanual Manipulation | 2024 | 2410.07864 | arXiv | 高 | ★★★★★ 扩散基础模型 |
| H02 | DA-VIL: Adaptive Dual-Arm Manipulation with RL | 2024 | 2410.19712 | arXiv | 中 | ★★★★ 自适应RL |
| H03 | Learning Dual-Arm Push and Grasp Synergy in Dense Clutter | 2024 | 2412.04052 | RA-L | 中 | ★★★★ 密集场景 |
| H04 | Bi-dexhands: Towards human-level bimanual dexterous manipulation | 2023 | — | IEEE Robotics | 89 | ★★★★★ 直接相关 |
| H05 | Bi-touch: Bimanual tactile manipulation with sim-to-real deep RL | 2023 | — | IEEE Robotics | 64 | ★★★★★ 触觉+双臂 |
| H06 | Stabilize to act: Learning to coordinate for bimanual manipulation | 2023 | — | CoRL | 63 | ★★★★★ 协调控制 |
| H07 | Maniptrans: Efficient dexterous bimanual manipulation transfer via residual learning | 2025 | — | CVPR | 61 | ★★★★★ 灵巧+迁移 |
| H08 | DexDiffuser: Generating dexterous grasps with diffusion models | 2024 | — | IEEE Robotics | 76 | ★★★ 扩散抓取 |

### 可变形物体操作相关 (Deformable Object Manipulation)

| ID | 论文标题 | 年份 | 来源 | 相关性 |
|----|----------|------|------|--------|
| D01 | Rapid Adaptation of Particle Dynamics for Generalized Deformable Object Mobile Manipulation | 2026 | arXiv:2603.1824 (李飞飞团队) | ★★★★ 粒子动力学 |
| D02 | MetaFold: 解耦轨迹规划的衣物折叠新范式 | 2025 | IROS 2025 | ★★★★ 衣物折叠 |
| D03 | Autonomous Bimanual Manipulation of Deformable Objects Using RL-Guided Adaptive Control | 2025 | ICRA | ★★★ 柔性体操作 |

---

## Step 2: Paper Triage — 快速筛选裁决

基于关键词匹配规则：双臂、微操作、灵巧手、操纵学习、机器人学习、多臂协调、柔性体

### DEEP_READ 候选 (建议优先处理)

**N01** — BiCoord (arXiv:2604.05831) — ★★★★★
- 裁决: DEEP_READ
- 理由: 2026年新基准测试，针对长视距时空协调，benchmark类型论文是项目重要参考

**N03** — π0.7 (arXiv:2604.15483) — ★★★★★
- 裁决: DEEP_READ  
- 理由: Physical Intelligence最新基础模型，Chelsea Finn + Sergey Levine联合署名，代表VLA前沿

**N09** — VLBiMan (ICLR 2026) — ★★★★★
- 裁决: DEEP_READ
- 理由: Vision-Language + Bimanual Manipulation + One-Shot + 可泛化性，高度相关

**H01** — RDT-1B (arXiv:2410.07864) — ★★★★★
- 裁决: DEEP_READ
- 理由: 扩散模型基础模型，双臂操作领域重要工作

**D01** — Rapid Adaptation of Particle Dynamics (arXiv:2603.1824) — ★★★★
- 裁决: SKIM_ONLY (深入分析可选)
- 理由: 李飞飞团队，可变形物体操作，但更偏mobile manipulation

### SKIM_ONLY 候选

**N02** — Task-Aware Bimanual Affordance Prediction — ★★★★
**N04** — MEM (arXiv:2603.03596) — ★★★★
**H02** — DA-VIL — ★★★★
**H03** — Dual-Arm Push and Grasp Synergy — ★★★★

### 排除 (低相关)

- 大多数纯灵巧手(non-bimanual)论文
- 无双臂协调机制的单一机械臂操作

---

## 优先处理建议

1. **必读**: BiCoord (N01), π0.7 (N03), VLBiMan (N09), RDT-1B (H01)
2. **建议读**: Task-Aware Affordance (N02), MEM (N04), DA-VIL (H02)
3. **项目背景参考**: Bi-dexhands, Bi-touch, Stabilize to act (从之前triage继承)

---

## 已知局限

1. **网络限制**: 无法直接访问 arXiv/Google Scholar/Hacker News
2. **引用数据缺失**: 无法获取实时引用数
3. **作者信息不完整**: 部分论文缺少完整作者列表
4. **会议信息待确认**: 部分论文的最终发表 venue 待查证

---

## 下一步建议

1. 使用代理或VPN访问 arXiv 获取完整论文信息
2. 通过 Semantic Scholar 或 Papers With Code 补充引用数据
3. 确认 BiCoord 和 VLBiMan 的完整作者和机构信息
4. 追踪 Physical Intelligence 团队(Chelsea Finn, Sergey Levine)的最新发表

---

*报告生成时间: 2026-04-25 06:00 GMT+8*
*采集引擎: SearXNG (Baidu + Bing)*
