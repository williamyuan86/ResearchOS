# Action-dependent POMDP 知识图谱

## 图谱概述

本知识图谱针对博士开题项目 **"Action-dependent POMDP for Embodied AI"** 构建，核心问题是建模动作引起的不完全观测 **P(o_t | s_t, a_t)**，应用场景为双臂焊接系统。

---

## 一、实体节点

### 1.1 核心方法 (Methods)

| 方法ID | 方法名称 | 来源 | 描述 |
|--------|----------|------|------|
| method:POMDP | POMDP | 基础概念 | 部分可观测马尔可夫决策过程，核心建模动作引起的不完全观测 |
| method:belief_update | 贝叶斯信念更新 | 推理方法 | 基于观测更新信念状态的概率推理过程 |
| method:active_perception | 主动感知 | 感知方法 | 通过动作选择主动获取信息，减少状态不确定性 |
| method:world_model | 世界模型 | 表示方法 | 学习环境动力学模型，支持长期规划和想象推理 |
| method:causal_inference | 因果推断 | 推理方法 | 从观测数据中推断因果关系，支持反事实推理 |
| method:TactileVAE | TactileVAE | OmniVTA | 自监督触觉编码器，使用3D标记位移捕捉接触诱导的表面变形 |
| method:双流视觉触觉世界模型 | 双流世界模型 | OmniVTA | 两流条件生成架构，分别建模视觉和触觉信号的时间演化 |
| method:LTD_Encoder | LTD Encoder | OmniVTA | Latent Tactile Differential Encoder，捕捉当前触觉与预测触觉差异 |
| method:反射控制器 | 60Hz反射控制器 | OmniVTA | 基于预测和观测触觉特征生成细粒度校正动作 |
| method:DRIS | DRIS | ManiDreams | Domain-Randomized Instance Set，分布式状态表示 |
| method:TSIP | TSIP | ManiDreams | Task-Specific Intuitive Physics，后端无关的前向动力学预测接口 |
| method:Caging_Constraints | Caging约束 | ManiDreams | 边界约束，限制不确定性增长，提供安全性保证 |
| method:采样预测约束循环 | 采样-预测-约束循环 | ManiDreams | 采样→预测→约束的规划循环 |
| method:分布式信念状态 | 分布式信念状态 | 概念 | 通过采样多个状态实例表示信念分布 |

### 1.2 任务 (Tasks)

| 任务ID | 任务名称 | 描述 |
|--------|----------|------|
| task:bimanual_manipulation | 双臂操作 | 双臂协同操作 |
| task:micro_manipulation | 微尺度装配 | 精密装配任务 |
| task:long_horizon | 长视距任务 | 需要长期规划的多步骤任务 |
| task:contact_rich_manipulation | 接触丰富操作 | 涉及持续物理接触的操作 |
| task:welding | 双臂焊接 | 本项目核心应用场景 |
| task:uncertainty_robust | 不确定性鲁棒操作 | 在各种不确定性下保持鲁棒 |

### 1.3 数据集 (Datasets)

| 数据集ID | 数据集名称 | 来源 | 规模 |
|----------|------------|------|------|
| dataset:OmniViTac | OmniViTac数据集 | OmniVTA | 21,879轨迹，86任务，100+物体 |
| dataset:ManiSkill3 | ManiSkill3 | ManiDreams | 机器人操作技能学习基准 |
| dataset:YCB | YCB物体数据集 | - | 标准化物体集合 |

### 1.4 论文 (Papers)

| 论文ID | 论文名称 | arXiv | 相关性 | 核心贡献 |
|--------|----------|-------|--------|----------|
| paper:OmniVTA | OmniVTA | 2603.19201 | 9/10 | 大规模视觉触觉数据集 + 世界模型框架 |
| paper:ManiDreams | ManiDreams | 2603.18336 | 8/10 | 不确定性感知操作规划框架 |

### 1.5 核心概念 (Concepts)

| 概念ID | 概念名称 | 描述 |
|--------|----------|------|
| concept:action_dependent_observation | 动作依赖观测 | P(o_t \| s_t, a_t) - 本项目核心问题 |
| concept:self_occlusion | 自遮挡 | 双臂操作中的遮挡问题 |
| concept:deformable_object | 可变形物体 | 如电缆、焊缝等 |
| concept:visibility | 可见性 | 感知系统对目标区域的可见程度 |
| concept:causal_state_estimation | 因果状态估计 | 利用因果推断进行状态估计 |
| concept:causal_recovery | 因果恢复 | 通过因果模型恢复缺失状态 |

---

## 二、关系边

### 2.1 方法间关系

| 关系ID | 源 | 目标 | 关系类型 | 描述 |
|--------|-----|------|----------|------|
| edge:1 | POMDP | 贝叶斯信念更新 | contains | POMDP框架包含信念更新机制 |
| edge:2 | POMDP | 主动感知 | triggers | POMDP价值函数驱动主动感知 |
| edge:3 | POMDP | 动作依赖观测 | models | POMDP建模动作依赖观测 |
| edge:4 | 世界模型 | 信念更新 | enables | 世界模型支持信念状态预测 |
| edge:14 | DRIS | 分布式信念状态 | implements | DRIS实现分布式信念状态 |
| edge:15 | 采样-预测-约束循环 | 贝叶斯信念更新 | implements | 采样-预测-约束循环实现信念更新 |
| edge:16 | 双流世界模型 | 世界模型 | is_instance_of | 双流世界模型是世界模型实例 |
| edge:17 | TactileVAE | 隐式神经表示 | uses | TactileVAE使用INR解码器 |
| edge:18 | LTD Encoder | 动作依赖观测 | captures | LTD Encoder捕捉动作引起的观测差异 |

### 2.2 论文-方法关系

| 关系ID | 源 | 目标 | 关系类型 |
|--------|-----|------|----------|
| edge:5 | OmniVTA | TactileVAE | proposes |
| edge:6 | OmniVTA | 双流世界模型 | proposes |
| edge:7 | OmniVTA | LTD Encoder | proposes |
| edge:8 | OmniVTA | 反射控制器 | proposes |
| edge:9 | OmniVTA | 动作依赖观测 | addresses |
| edge:10 | ManiDreams | DRIS | proposes |
| edge:11 | ManiDreams | TSIP | proposes |
| edge:12 | ManiDreams | Caging约束 | proposes |
| edge:13 | ManiDreams | 采样-预测-约束循环 | proposes |

### 2.3 任务-方法/概念关系

| 关系ID | 源 | 目标 | 关系类型 | 描述 |
|--------|-----|------|----------|------|
| edge:19 | 焊接 | 双臂操作 | is_instance_of | 焊接是双臂操作实例 |
| edge:20 | 焊接 | 自遮挡 | suffers_from | 焊接面临自遮挡问题 |
| edge:21 | 焊接 | 可变形物体 | involves | 焊接涉及可变形物体 |
| edge:22 | 焊接 | POMDP | requires | 焊接需要POMDP框架 |
| edge:23 | 接触丰富操作 | TactileVAE | benefits_from | 接触丰富操作可从触觉编码受益 |
| edge:24 | 不确定性鲁棒操作 | DRIS | benefits_from | 鲁棒操作可从DRIS受益 |

---

## 三、关键洞见

### 3.1 论文与 Action-dependent POMDP 的关联

#### OmniVTA (相关性: 9/10)
- **直接研究 P(o_t|s_t,a_t)**：触觉感知如何受动作影响，是该问题的典型案例
- **世界模型学习条件观测模型**：P(o_{t+k}|s_t, a_{t:t+k})
- **反射控制器实现闭环反馈**：类似于POMDP中的状态估计更新
- **LTD Encoder 捕捉观测差异**：类似于POMDP中的信念更新

#### ManiDreams (相关性: 8/10)
- **显式处理三种不确定性**：感知、参数、结构不确定性
- **DRIS 本质上是信念状态的分布式表示**：b(s) = { (s_t^(i), c^(i)) }
- **采样-预测-约束循环 ≈ 贝叶斯信念更新**
- **Caging约束 类似于价值函数或安全约束**

### 3.2 可迁移到焊接场景的方法

| 方法 | 迁移思路 |
|------|----------|
| 双流世界模型 | 视觉-传感器融合的焊接状态预测 |
| 60Hz反射控制 | 焊接过程实时校正 |
| TactileVAE | 焊接传感器信号（电流、电压、温度）编码 |
| DRIS | 焊接参数不确定性建模（材料特性、热传导） |
| Caging约束 | 焊接安全边界设定 |
| 采样-预测-约束循环 | 焊接过程在线调整 |

### 3.3 现有方法的不足 (Gap Analysis)

| Gap | 影响 | 解决方向 |
|-----|------|----------|
| 缺乏动作-观测因果关系的显式建模 | 无法区分观测变化是源于动作还是环境 | 引入因果推断机制 (Paper 2) |
| 世界模型预测范围较短 | 无法支持多步骤焊接任务完整规划 | 层次化规划 + 因果恢复 (Paper 3) |
| 依赖高频率触觉传感器 | 焊接场景需要适配 | 开发焊接专用传感器融合方案 |
| 针对桌面操作，焊接环境极端 | 高温、烟尘、强电磁干扰 | 设计鲁棒感知和误差恢复机制 |

---

## 四、三篇论文框架

本项目规划三篇论文形成完整技术路线：

| 论文 | 定位 | 核心内容 | 已有工作 |
|------|------|----------|----------|
| Paper 1 | Visibility-aware Active Perception | P(o_t\|s_t,a_t) 建模 | OmniVTA ✓ |
| Paper 2 | Causal State Estimation | 信念状态表示，不确定性传播 | ManiDreams ✓ |
| Paper 3 | Causal Decision & Recovery | 因果决策，因果恢复，系统集成 | 待完成 |

---

## 五、图谱统计

- **总节点数**: 43
  - 方法: 16
  - 任务: 6
  - 数据集: 3
  - 论文: 2
  - 概念: 6
- **总边数**: 29
- **知识来源**: 2篇深度分析论文

---

*图谱生成时间：2026-03-22*
