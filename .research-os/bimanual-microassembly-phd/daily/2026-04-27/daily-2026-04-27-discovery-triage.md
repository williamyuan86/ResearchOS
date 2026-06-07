# 每日论文更新 — 2026-04-27
## 项目：bimanual-microassembly-phd

> **执行时间**：2026-04-27 15:20 (CST)
> **执行方式**：主 agent 补做（cron 今日 run 未完成）
> **状态**：全流程完成

---

## 执行摘要

| 步骤 | 状态 | 说明 |
|------|------|------|
| Discovery | ✅ | 60 篇候选（C01-C60） |
| 去重过滤 | ✅ | 0 篇已知，60 篇全新 |
| Triage | ✅ | 22 DEEP_READ / 32 SKIM_ONLY / 6 REJECT |
| KG 更新 | ⏳ | 待后台执行 |
| 飞书报告 | ✅ | 本报告 |

---

## Triage 结果

| 分类 | 数量 |
|------|------|
| **DEEP_READ** | 22 篇 |
| **SKIM_ONLY** | 32 篇 |
| **REJECT** | 6 篇 |

### REJECT 名单（6篇，明显不相关）
- C01 DockAnywhere（移动单臂操作，无双臂）
- C03 Vision-Closed-Loop Agent（通用规划，非具体操作）
- C17 JailWAM（安全攻击，无关操作）
- C20 MorphoGuard（ morphology-based，涉 MorphoGuard）
- C27 GAZELOAD（眼动数据集，非操作）
- C35 Perceptive Humanoid Parkour（人形跑酷，无操作）

---

## 🆕 DEEP_READ 论文（22篇，按相关性排序）

### 第一梯队 — 直接核心（8篇）

| 优先级 | ID | 论文 | arXiv | 核心价值 |
|--------|-----|------|-------|---------|
| ⭐⭐⭐⭐⭐ | C30 | **MEM: Multi-Scale Embodied Memory** | 2603.03596 | 长时程记忆模块（episodic+semantic+procedural），直接解决误差累积问题 |
| ⭐⭐⭐⭐⭐ | C31 | **Steerable VLA: 分层控制** | 2602.13193 | Hierarchical VLA + 可控策略，人在环路实时干预必备架构 |
| ⭐⭐⭐⭐⭐ | C32 | **Cross-Hand Latent Representation** | 2603.10158 | 双手协调的跨手潜在表示，直接解决双手协同问题 |
| ⭐⭐⭐⭐⭐ | C15 | **CRAFT: Video Diffusion双肢数据生成** | 2604.03552 | 视频扩散生成 Sim2Real 双臂数据，解决数据稀缺 |
| ⭐⭐⭐⭐⭐ | C14 | **BiCoord: 双肢Benchmark** | 2604.05831 | 首个双肢协调专用 benchmark + BCE 指标 |
| ⭐⭐⭐⭐ | C25 | **SUBTA: 用户引导双肢遥操作** | 2603.10459 | 双肢遥操作框架，直接可用于数据采集 |
| ⭐⭐⭐⭐ | C28 | **A3D: Affordance双肢装配** | 2601.11076 | 可供性驱动的双肢装配，自适应协调 |
| ⭐⭐⭐⭐ | C02 | **DEX-Mouse: 力反馈灵巧手遥操作** | 2604.15013 | 低成本通用遥操作接口，支持力反馈数据采集 |

### 第二梯队 — 高度相关（8篇）

| 优先级 | ID | 论文 | arXiv | 核心价值 |
|--------|-----|------|-------|---------|
| ⭐⭐⭐⭐ | C12 | **Task-Aware双肢可供性预测** | 2604.08726 | VLM 引导语义-几何推理，双肢任务感知 |
| ⭐⭐⭐⭐ | C13 | **TAMEn: 触觉感知数据采集** | 2604.07335 | 触觉闭环数据采集引擎，接触-rich任务 |
| ⭐⭐⭐⭐ | C42 | **BiNoMaP: 双肢非抓取操作** | 2509.21256 | 非抓取操作类别级学习，补充操作模式 |
| ⭐⭐⭐⭐ | C43 | **PerAct2: 双肢操作Benchmark** | 2407.00278 | 网格体双肢操作 benchmark，Lang3D 格式 |
| ⭐⭐⭐⭐ | C55 | **DemoBot: 高效双肢最小示教** | 2601.01651 | 最小示教高效学习，直接减少数据需求 |
| ⭐⭐⭐⭐ | C33 | **How to Peel with a Knife** | 2603.03280 | 细粒度操作与人类偏好对齐，高精度任务 |
| ⭐⭐⭐ | C24 | **CoViLLM: LLM人-机装配** | 2603.11461 | LLM 驱动的自适应人-机协作装配框架 |
| ⭐⭐⭐ | C45 | **Bi-Manual Block Assembly Sim2Real** | 2303.14870 | 积木组装 Sim2Real RL，直接任务匹配 |

### 第三梯队 — 参考价值（6篇）

| 优先级 | ID | 论文 | arXiv | 核心价值 |
|--------|-----|------|-------|---------|
| ⭐⭐⭐ | C60 | **Articulation双肢长时程** | 2603.08390 | 关节建模 + 长时程双肢操作 |
| ⭐⭐⭐ | C29 | **Symbolic双肢任务规划** | 2601.00978 | VLM 语义规划 + 双肢结构化组装 |
| ⭐⭐⭐ | C34 | **D-REX: Sim2Real灵巧抓取** | 2603.01151 | 可微分 Sim2Real 引擎，灵巧抓取 |
| ⭐⭐⭐ | C54 | **Mobile ALOHA** | 2401.02117 | 低成本全身遥操作基准（必读经典） |
| ⭐⭐ | C53 | **RDT-1B: 双肢扩散基础模型** | 2410.07864 | 扩散基础模型，1B参数 |
| ⭐⭐ | C59 | **Plan双肢强化学习** | 2510.25634 | 双肢强化学习任务规划 |

---

## SKIM_ONLY 参考清单（32篇）

以下论文有参考价值但无需深度精读：
- C04 ActiveGlasses（主动视觉学习）
- C05 ViVa（视频生成价值模型）
- C06 Action Images（多视角视频生成策略）
- C07 World Action Verifier（世界模型自改进）
- C08 ProgressVLA（进度引导扩散策略）
- C09 Hybrid Foundation Models（基础模型混合框架）
- C10 Whole-Body Mobile Manipulation（移动全身操作）
- C11 IMPACT（工业装配动作理解数据集）
- C16 RoCo Challenge AAAI 2026（协作操作挑战赛）
- C18 AnyUser（草图→机器人意图）
- C19 Drift-Based Policy（在线机器人控制）
- C21 Space Robotic Manipulation（空间机器人操作）
- C22 AR遥操作阻抗控制（AR + 阻抗控制）
- C23 ExpressMM（移动操作行为）
- C26 VLM双纠正（语义+物理纠正）
- C36 DreamDojo（世界模型）
- C37 AffordSim（可供性数据生成）
- C38 Self-Evolving Diffusion（自演化扩散策略）
- C39 Controllable World Model（可控世界模型）
- C40 Unified VLA（通用VLA）
- C41 Diffusion from Primitive Skills（扩散策略原语）
- C44 Teach Once（单次示教双肢）
- C46 Variable Compliance（可变柔顺控制）
- C47 3D-ViTac（触觉传感）
- C48 AhaRobot（低成本双肢移动平台）
- C49 Behavioral Compression（行为压缩）
- C50 On-Device Diffusion（设备端扩散）
- C51 Consistency Policy（一致性策略）
- C52 Cosmos Policy（视频微调）
- C56 Imitation Learning（模仿学习）
- C57 ARMimic（人示教学习）
- C58 BiGym（移动双肢基准）

---

## 关键发现

1. **MEM (C30)** 成为新最高优先级 — 多尺度记忆模块直接解决双臂微装配的核心瓶颈（误差累积和长时程任务）
2. **CRAFT (C15)** 视频扩散数据生成路线进一步确认，与 π₀.₇ 的数据效率路线高度互补
3. **Cross-Hand (C32)** 直接解决双手协调表示问题，是等变方法的有力竞争者
4. 触觉数据采集路线出现多个方案（TAMEn, DEX-Mouse），说明这是下一阶段数据收集的关键战场

---

*报告生成时间: 2026-04-27 15:20 CST*
