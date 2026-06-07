# Daily Report — 2026-04-18
## Project: bimanual-microassembly-phd
## Pipeline: Full Run (Discovery → Triage → Knowledge Graph → Report)

---

## Stage 1: Paper Discovery ✅

**三条搜索线综合执行：**

| 线 | 来源 | 扫描量 | 发现数 |
|---|------|--------|--------|
| Line 1 | arXiv: "bimanual dual-arm manipulation robot" (2023–2026) | 52篇 | 29篇 |
| Line 2 | Sergey Levine 最新 arXiv (2025–2026) | 50篇 | 2篇 |
| Line 3 | Hacker News (news.ycombinator.com) | 30篇 | 0篇 |

**总计发现：31篇候选论文**

---

## Stage 2: Paper Triage ✅

**分诊结果（31篇）：**

| Verdict | Count | 说明 |
|---------|-------|------|
| DEEP_READ | 9 | 与双臂微操作高度相关，需深度分析 |
| SKIM_ONLY | 19 | 相关但非核心；按需查阅 |
| REJECT | 3 | 不相关或不聚焦 |

**DEEP_READ 清单：**

1. `2604.03552` — CRAFT: Video Diffusion for Bimanual Robot Data Generation
2. `2603.20236` — EnergyAction: Unimanual to Bimanual Composition with Energy-Based Models
3. `2603.15265` — MoE-ACT: Scaling Multi-Task Bimanual Manipulation with Sparse MoE Transformers
4. `2602.05513` — DECO: Decoupled Multimodal Diffusion Transformer for Bimanual Dexterous Manipulation
5. `2601.12116` — BiKC+: Bimanual Hierarchical Imitation with Keypose-Conditioned Coordination-Aware Policies
6. `2510.23016` — ManiDP: Manipulability-Aware Diffusion Policy for Posture-Dependent Bimanual Manipulation
7. `2509.21723` — VLBiMan: Vision-Language Anchored One-Shot Demo Enables Generalizable Bimanual Manipulation (ICLR 2026)
8. `2505.13667` — Adaptive Diffusion Constrained Sampling for Bimanual Robot Manipulation (ICRA 2026)
9. `2510.21771` — Improving AI-powered Affordable Robotics for Assistive Tasks (CoRL 2025)

---

## Stage 3: Knowledge Graph Update ✅

**节点增加：**
- Paper nodes: +9
- Method nodes: +9
- Dataset nodes: +5
- Metric nodes: +9
- **Total new nodes: +32**

**边增加：**
- Paper → Method (uses): 18
- Method → Method (extends/family): 9
- Paper → Problem (solves): 9
- **Total new edges: +36**

**全局图谱更新：**
- 更新文件：`bimanual-microassembly-phd-graph-20260417.json`
- 新版本：2.2.0
- 累计 Paper nodes: 16
- 累计 Method nodes: 28

**新兴趋势信号：**
1. Video Diffusion + Robot Data (CRAFT, HumanoidGen, RoboTwin series)
2. MoE for Multi-Task Bimanual (sparse routing solves task interference)
3. VLA + Manipulation (VLBiMan, CoFreeVLA; VLMs as policy backbone)
4. Constrained Diffusion Sampling (safety + task constraints)
5. Touch-based Tactile Sensing (DECO adapter, Touch G.O.G.)

---

## Output Files

| File | Description |
|------|-------------|
| `daily/2026-04-18/1-discovery.md` | Discovery 报告 |
| `daily/2026-04-18/2-triage.md` | Triage 报告 |
| `daily/2026-04-18/3-knowledge-graph.md` | 知识图谱更新报告 |
| `daily/2026-04-18/4-project-report.md` | 本文件（综合报告） |
| `bimanual-microassembly-phd-graph-20260417.json` | 已更新的全局图谱文件 |

---

*Pipeline completed at 2026-04-18 06:00 UTC.*