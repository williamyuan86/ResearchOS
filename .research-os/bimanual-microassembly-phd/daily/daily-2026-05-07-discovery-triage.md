# 🔔 每日论文更新 — 2026-05-07
项目：bimanual-microassembly-phd

> **执行时间**：2026-05-07 06:00 (Asia/Shanghai）  
> **数据来源**：2026-05-05 批次 arXiv cs.RO 新提交 + 三路搜索扩展  
> **状态**：✅ 完成（飞书已推送）

---

## 🆕 新论文（2 篇，去重后确认全新）

去重对比：12 篇候选 vs 37 篇已索引资产 → 12 篇均不在资产中（arXiv ID 精确匹配无命中）

### DEEP_READ（2 篇）— 与双臂微操作高度相关，推荐优先阅读

| ID | 标题 | 年份 | 会议/期刊 | arXiv ID | 一句话推荐理由 |
|----|------|------|-----------|----------|---------------|
| D01 | **MSACT: Multistage Spatial Alignment for Stable Low-Latency Fine Manipulation** | 2026 | arXiv cs.RO | 2605.00475 | ⭐⭐⭐⭐⭐ **最直接相关**：在 ALOHA 双臂平台验证，多阶段空间注意力 + temporal alignment loss 稳定视觉漂移，低延迟推理，精密操作核心技能 |
| D02 | **A Model-based Visual Contact Localization and Force Sensing System for Compliant Robotic Grippers** | 2026 | IEEE RAL | 2605.00307 | ⭐⭐⭐⭐ **直接相关**：逆有限元分析视觉力传感，迭代接触定位，RMSE 0.23N，soft gripper 力反馈，micro-assembly 精密力控核心模块 |

### DEEP_READ 论文快速摘要

**D01 — MSACT (2605.00475)**
- 核心问题：双臂精密操作中，低延迟控制与稳定视觉定位之间的 tradeoff
- 方法：多阶段空间注意力模块（提取稳定 2D attention points）+ temporal alignment loss（自监督对齐预测注意力序列与未来帧视觉特征），基于 ACT + ResNet 视觉先验
- 在 ALOHA 双臂平台验证，任务成功率↑、注意力漂移↓、推理延迟低
- 意义：ALOHA 平台直接匹配，fine manipulation + low-latency 双重保障

**D02 — Force Sensing for Soft Grippers (2605.00307)**
- 核心问题：软体夹爪抓取力估计，防止损坏精细物体
- 方法：迭代接触定位 + 在线 3D 重建 + 逆有限元分析（Inverse FEA），从 wrist camera RGB-D 图像提取结构关键点
- 实时力估计：RMSE 0.23N（负载阶段），对遮挡和未见物体鲁棒
- 意义：micro-assembly 保护性力反馈的核心硬件/算法参考

---

## ⚠️ 去重确认（0 篇，已在资产中）

2026-05-05 批次 12 篇候选经 arXiv ID 精确匹配资产库（37 篇已索引），**0 篇命中**，12 篇均为全新论文。

---

## 📋 其余候选（已做快速分诊）

| 裁决 | 数量 | 代表论文 |
|------|------|---------|
| SKIM_ONLY | 7 | Affordance Agent Harness, KernelSOS TrajOpt, FlexiTac, DOT-Sim, MotuBrain, LaST-R1, GS-Playground |
| REJECT | 3 | Learning Tactile-Aware Quadrupedal, FreeOcc, Embodied Interpretability（均非双臂操作） |

---

## 🔍 三路搜索摘要

- **路径1（顶会高引）**：arXiv cs.RO 2026-04-28 至 2026-05-02 新提交，发现 12 篇相关候选
- **路径2（顶尖科学家追踪）**：近期 Sergey Levine / Chelsea Finn / Pieter Abbeel 无新增高度相关内容
- **路径3（Hacker News）**：当日 AI/ML/Robotics 热帖无涉及双臂微操作原始论文

---

## 📊 知识图谱更新

本次新增 2 篇 DEEP_READ 论文节点：
- 新增方法节点：Multistage Spatial Attention, Temporal Alignment Loss, Inverse FEA, Iterative Contact Localization
- 新增问题节点：Visual Drift in Fine Manipulation, Soft Gripper Force Estimation
- 新增数据集：ALOHA（双臂验证）
- 增量 merge 到全局图谱：`.research-memory/graphs/exports/graph-store.json`

---

## 📁 资产写入记录

本次创建的论文资产（12 篇）：
- `paper_arxiv_2605_00475.json`（MSACT，DEEP_READ）
- `paper_arxiv_2605_00307.json`（Force Sensing，DEEP_READ）
- `paper_arxiv_2605_00663.json`（Affordance Agent Harness）
- `paper_arxiv_2604_27175.json`（KernelSOS TrajOpt）
- `paper_arxiv_2604_28156.json`（FlexiTac）
- `paper_arxiv_2604_27367.json`（DOT-Sim）
- `paper_arxiv_2604_27792.json`（MotuBrain）
- `paper_arxiv_2604_28192.json`（LaST-R1）
- `paper_arxiv_2605_00159.json`（E2 DT）
- `paper_arxiv_2604_25459.json`（GS-Playground）
- `paper_arxiv_2605_00416.json`（Learning while Deploying）
- `paper_arxiv_2605_00623.json`（Recovering Hidden Reward）

---

> Pipeline：Research OS 2.4 | paper-discovery 2.2.0 | paper-triage 2.7.0 | knowledge-graph-builder 2.2.0  
> 飞书报告已发送至 ou_cdedda5ab29ef5a425e228126d8836d9