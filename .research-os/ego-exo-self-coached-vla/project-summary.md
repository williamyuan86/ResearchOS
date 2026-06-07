# Ego-Exo Self-Coached VLA

## 项目概述

**核心问题**：如何用低成本方式训练具备自我纠错能力的视觉-语言-动作模型（VLA）？

**灵感来源**：自学游泳——看第三人称教学视频形成动作标准，下水后用身体反馈（水感、阻力、呛水）自我纠错，不需要教练在场。

**核心思路**：看别人做 → 形成标准 → 自己尝试 → 用多模态反馈纠错 → 更新策略

---

## 四步闭环

```
第三人称教学视频
→ 关键步/关键帧定位
→ VLM生成可执行技能图谱 (Skill Schema)
    {步骤、对象、动作、状态变化、关键姿态、失败模式、感知证据}

第一人称执行视频 + 机器人状态
→ 对齐到 Skill Schema
→ 判断 progress / error / missing step / wrong order / state failure
→ 生成 reward + critique + next subgoal

带 reward/critique 的机器人数据
→ Critique-conditioned Hindsight Replay (Language-HER)
→ VLA post-training (reward-weighted BC / offline RL)
```

---

## 三大核心贡献

### Contribution 1: Exo-to-Schema
从第三人称教学视频中自动构建 Executable Skill Schema，包含：
- step order
- preconditions
- action evidence (observed_from_exo)
- object-state transition
- physical priors (inferred_physical_priors)
- required ego verification (required_ego_verification)
- failure modes
- recovery hints

### Contribution 2: Schema-grounded Ego Critic
用第一人称执行视频 + 机器人状态，对照 Skill Schema 输出：
- progress score
- step completion
- failure mode (封闭 taxonomy)
- missing evidence
- next subgoal
- textual critique

### Contribution 3: Critique-conditioned VLA Improvement
比较 reward-only vs reward + critique-conditioned VLA 微调效果。

---

## Skill Schema 三分法（关键创新）

```json
{
  "observed_from_exo": ["hand approaches cup", "cup is lifted", "cup is tilted above bowl"],
  "inferred_physical_priors": [
    "stable grasp is required before lifting",
    "wrist rotation is required for pouring",
    "container opening should face target bowl"
  ],
  "required_ego_verification": [
    "gripper width remains stable",
    "wrist roll angle increases",
    "cup remains above bowl",
    "liquid/object flow is observed",
    "bowl content increases"
  ]
}
```

**设计原则**：
- Exo 视频负责观察动作时序
- Embodied KB 负责补充物理先验
- Ego 执行阶段负责验证不可见证据

---

## Failure Mode Taxonomy（闭环结构）

```python
class EgoCriticResult(BaseModel):
    step_id: int
    completion_status: Literal["not_started", "in_progress", "completed", "failed", "uncertain"]
    failure_mode: Literal[
        "none", "wrong_object", "grasp_unstable", "object_dropped",
        "insufficient_force", "insufficient_rotation", "excessive_force",
        "wrong_order", "missed_target", "collision",
        "state_not_changed", "occluded_or_unverifiable", "other"
    ]
    evidence_found: List[str]
    evidence_missing: List[str]
    confidence: float
    reward_score: float
    suggested_correction: str
```

---

## Language-HER 解法

**问题**：失败轨迹没有 corrected actions，直接当监督会教坏模型。

**解法**：
- **版本A（检索）**：从成功轨迹库中检索相似状态的正确动作片段
- **版本C（Oracle）**：在仿真环境中用 scripted expert 生成 corrected action

---

## 实验规划

### Stage 0: 诊断验证（不训策略）
任务：CALVIN `open drawer`
轨迹类型：success / touch_no_pull / wrong_handle / slip / collision

验证指标：
- failure_mode F1
- step completion accuracy
- reward vs GT progress Spearman
- 人类对 critique 有用性判断

### Stage 1: Critique-conditioned Replay
用 Diffusion Policy / ACT 做验证：
```
obs + task → action
obs + task + critique → corrected action
```

### Stage 2: OpenVLA / Octo 微调对比
```
OpenVLA baseline
+ reward-weighted fine-tuning
+ critique-conditioned fine-tuning
+ critique-conditioned + curriculum
```

---

## 已调研关键论文

| 论文 | 年份 | 相似度 | 关键贡献 |
|------|------|--------|---------|
| Step Differences in Instructional Video | 2024 | 极高 | "参考how-to vs 用户执行"步骤差异比较 |
| Exo2EgoDVC | 2025 | 极高 | 第三人称→第一人称 dense captioning 迁移 |
| EgoExoLearn | 2024 | 高 | 异步双视角 demonstration-following |
| GUIDE | 2024 | 高 | guideline-guided 步骤拆解 |
| RL-VLM-F | 2024 | 高 | VLM反馈用于强化学习 reward |
| GR-1 | - | 高 | 视频生成式预训练 robot manipulation |
| EgoPER | 2024 | 高 | 第一人称错误检测 |
| ProTAS | 2024 | 高 | 在线动作分割与进度预测 |
| Sync | 2024 | 高 | ego/exo 未标注同步迁移 |
| CrossTask | 2019 | 中高 | 弱监督步骤定位 |
| LocVTP | 2022 | 中高 | 视频-文本定位预训练 |
| XIRL | 2021 | 中 | 跨embodiment奖励学习 |
| VLM-RMs | 2025 | 高 | 视觉语言模型机器人奖励 |

---

## 文献关键结论

1. **VLM 步骤拆解仍然很弱**：GUIDE 实验中 mPLUG-Owl step captioning 只有 5.5 METEOR；需要 guideline-guided 才能改善
2. **跨视角一致性是核心瓶颈**：EgoExoBench 测试 13 个 SOTA MLLM 在语义对齐、视角关联、时序推理上全面吃力
3. **完成度评估有数据+基线，但距离可靠 reward 有差距**：EgoPER EDA 57.0%，CaptainCook4D 66.8 Precision
4. **在线时序模型退化严重**：ASFormer 从离线81.8%掉到在线19.8%

---

## 定位声明

> We propose Self-Coached VLA, an ego-exo robot learning framework that converts third-person instructional videos into executable skill schemas, uses first-person execution traces to produce structured rewards and natural-language critiques, and improves robot policies through critique-conditioned hindsight replay.

**不是**：纯 VLM 视频理解论文 / 纯 VLA 训练论文
**是**：具身自我纠错奖励生成框架（核心贡献：reward/data construction framework）

---

## 项目状态

- **创建时间**：2026-05-19
- **当前阶段**：1.1 DISCOVERY
- **下一步**：paper-discovery（基于调研报告中的搜索线初始化）
- **每日 cron**：已配置，每日 06:00 CST 自动执行 discovery + triage