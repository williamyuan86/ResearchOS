# Paper Triage 总结

## 项目信息
- **项目**: Action-dependent POMDP for Embodied AI
- **核心问题**: P(o_t | s_t, a_t) - 动作引起的不完全观测
- **应用场景**: 双臂焊接系统
- **评估日期**: 2026-03-22

---

## Triage 结果概览

| 判定 | 数量 | 论文 |
|------|------|------|
| **DEEP_READ** | 2 | OmniVTA, ManiDreams |
| **SKIM_ONLY** | 3 | GoC-MPC, ATG-MoE, MemoAct |
| **REJECT** | 3 | GSMem, ABD-Net, CSSDF-Net |

---

## HIGH Priority 论文 (需深入阅读)

### 1. OmniVTA (arXiv:2603.19201) - ✅ DEEP_READ

**标题**: Visuo-Tactile World Modeling for Contact-Rich Robotic Manipulation

**核心贡献**:
- 大规模视觉-触觉数据集 (21,000+ 轨迹, 86任务, 100+ 物体)
- 两流视觉-触觉世界模型预测短期接触演化
- 60Hz 反射控制器闭环修正

**与本项目的相关性**: ⭐⭐⭐⭐⭐

OmniVTA 直接研究了**触觉感知如何受动作影响**——这正是 P(o_t|s_t,a_t) 的具体体现。核心思想是将触觉信号从被动观测转变为主动建模 contact dynamics 的工具。触觉编码器+世界模型+闭环控制 的架构是 action-dependent perception 的典型实现。

**可扩展性**: 触觉建模思想可直接迁移到焊接场景。双臂操作中的接触力感知、不完全观测场景高度相关。

---

### 2. ManiDreams (arXiv:2603.18336) - ✅ DEEP_READ

**标题**: Uncertainty-aware Manipulation via Intuitive Physics

**核心贡献**:
- 明确处理三种不确定性：感知不确定性、参数不确定性、结构不确定性
- 分布式状态表示 + 后端无关动力学预测
- sample-predict-constrain 循环

**与本项目的相关性**: ⭐⭐⭐⭐⭐

ManiDreams 与 POMDP 的核心思想**完全一致**：将不确定性从需要消除的噪声转变为需要建模和约束的实体。三种不确定性正好对应 POMDP 中信念状态需要处理的问题。

**可扩展性**: 不确定性传播思想对焊接场景至关重要。焊缝跟踪、接触力变化都可以用该框架建模。

---

## MEDIUM Priority 论文 (快速浏览)

### 3. GoC-MPC (arXiv:2603.18400) - SKIM_ONLY

**标题**: Graph-of-Constraints Model Predictive Control for Reactive Multi-agent TAMP

**评估**: 约束图+MPC 方法可用于双臂协调的约束建模，但对 action-dependent perception 贡献有限。

---

### 4. ATG-MoE (arXiv:2603.19029) - SKIM_ONLY

**标题**: Autoregressive Trajectory Generation with Mixture-of-Experts for Assembly Skill Learning

**评估**: 多模态到轨迹的端到端映射有价值，但缺乏对 action 如何改变观测的显式建模。可用于轨迹生成但需与 POMDP 结合。

---

### 5. MemoAct (arXiv:2603.18494) - SKIM_ONLY

**标题**: Atkinson-Shiffrin-Inspired Memory-Augmented Visuomotor Policy

**评估**: 层次记忆设计对长程焊接任务有价值，但与 action-dependent perception 的结合需要进一步探索。

---

## REJECT 论文

| 论文 | 原因 |
|------|------|
| GSMem (2603.19137) | 空间记忆重建，与 action-dependent perception 关联弱 |
| ABD-Net (2603.19078) | 物理先验建模，与不完全观测问题无关 |
| CSSDF-Net (2603.18669) | 碰撞避免，非核心研究问题 |

---

## 核心洞察

### 1. 什么是 action-dependent perception 的核心？

从 DEEP_READ 论文中提取的关键思想：

1. **OmniVTA**: 动作会改变触觉观测 → 需要建模 contact dynamics 作为 action-conditioned 过程
2. **ManiDreams**: 不确定性需要被建模和传播，而非消除 → POMDP 信念更新的核心

### 2. 对焊接场景的直接价值

- **OmniVTA**: 双臂焊接中的接触力感知、焊缝观测都受动作影响
- **ManiDreams**: 焊接中的不确定性（工件误差、热变形、视觉遮挡）

### 3. 进一步探索方向

1. 如何将触觉世界模型 (OmniVTA) 的思想扩展到更一般的观测模态？
2. 如何将不确定性框架 (ManiDreams) 与双臂协调结合？
3. 如何处理长程任务中的状态跟踪 (MemoAct) 与 action-dependent perception 的结合？

---

## 文件输出

- JSON 结果: `.research-os/embodied-action-pomdp/runs/triage_results.json`
- 本摘要: `.research-os/embodied-action-pomdp/summaries/triage_summary.md`
