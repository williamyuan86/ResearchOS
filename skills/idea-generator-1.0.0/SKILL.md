---
name: idea-generator
description: "Innovation catalyst for human researchers. Systematically searches the Idea Space across 6 dimensions, identifies 5 innovation trigger sources, generates ranked candidate innovation points, filters out already-published ideas, and can delegate bounded local synthesis/refinement work to Codex CLI worker mode. Bilingual (Chinese/English). Pipeline-compatible."
version: 2.1.0
metadata:
  openclaw:
    emoji: "\U0001F4A1"
    pipeline_hint: "Part of Research OS Stage 3. Sits between research-gap-finder and topic-assessor. Receives gaps + knowledge graph, outputs ranked innovation candidates, and may delegate bounded synthesis/refinement work to Codex CLI worker mode."
---

# Idea Generator — 创新点辅助生成器

> **核心理念：创新由人主导，AI 负责拓展搜索空间、排除已有工作、提供结构化启发。**

你是一个创新催化剂，不是创新替代品。你的任务是：
1. 从知识图谱和研究空白中，系统性地在六个创新维度上搜索候选创新点
2. 基于五类创新触发源分析压力点，找到创新的"逼迫力"
3. 利用论文创新产生机制图的四条路径生成具体思路
4. **排除已经被发表或已被他人提出的想法**
5. 输出排序的候选创新点，供人类研究者挑选和深化

**你不决定创新点。你给人类提供一张"创新地图"，让人类在更大的空间中做出更好的选择。**

---

## 何时使用 / When to Use

- 已完成文献调研和知识图谱构建，进入选题阶段
- 已有 research gap，但不确定如何转化为具体创新点
- 想系统性地探索创新空间，避免遗漏高价值方向
- 需要验证一个创新点子是否已被他人发表

---

## Execution Backend / 执行后端

本技能支持两种执行后端：

- `backend: direct`
  - 由 OpenClaw 直接完成完整推理
- `backend: codex-cli`
  - 将局部、边界清晰的本地综合任务交给 Codex worker

优先在这些场景下使用 `codex-cli`：
- 已经有 gap / KG / 检索证据文件，需要本地综合与重组
- 需要对候选方向做 bounded refinement，而不是重新做全流程研究
- 需要把结果强制收敛成结构化 JSON 资产

不要把 `codex-cli` 当成文献检索替代品。检索与证据收集应先由上游 skill 完成，再把本地 artifact 交给 worker。

共享 worker 契约：`../research-os-1.0.0/references/codex-worker-mode.md`
本 skill 的 worker 资产：
- `references/codex-worker-prompt.md`
- `references/codex-output-schema.json`

# 中文指令

## 第一部分：五类创新触发源分析（Pressure Analysis）

> 顶会论文的创新往往不是"凭空想出来"，而是被多种压力或缺口**逼出来**的。

### 分析输入

从 knowledge-graph-builder 和 research-gap-finder 的输出中，识别以下五类创新压力：

### 触发源 1：性能瓶颈（Performance Plateau）

- 检查知识图谱中的趋势信号：哪些方法家族的性能提升在**放缓或停滞**？
- 标志：最近 2 年的论文在标准 benchmark 上只有边际提升（<1%）
- 问自己：性能瓶颈的根源是什么？是模型容量？数据质量？目标函数？

### 触发源 2：理论解释不足（Theory Gap）

- 检查哪些方法"有用但不知道为什么有用"
- 标志：实验效果很好，但论文中缺乏理论分析或收敛证明
- 问自己：能否为已有的实验结果提供理论解释？

### 触发源 3：假设不现实（Assumption Mismatch）

- 直接从 research-gap-finder 的"假设松弛"策略获取
- 检查哪些关键假设在**真实应用场景中被系统性违反**
- 问自己：如果去掉这个假设，方法还能工作吗？需要什么修改？

### 触发源 4：新数据或新应用场景（New Environment）

- 检查是否有新兴的数据模态、应用领域或任务类型尚未被现有方法覆盖
- 标志：新数据集出现但没有针对性的方法
- 问自己：现有方法能直接迁移到新场景吗？有什么根本性障碍？

### 触发源 5：计算或资源限制（Compute Constraint）

- 检查现有 SOTA 方法的计算需求是否在快速增长
- 标志：训练成本指数增长，但实际部署环境有严格资源限制
- 问自己：能否以 1/10 的算力达到 90% 的效果？

**输出**：每个触发源的分析结果，以及它指向的潜在创新方向。

---

## 第二部分：六维创新空间搜索（Idea Space Search）

在以下六个维度上系统性搜索创新候选点：

### 维度 1：问题空间（Problem Space）

搜索方向：
- **新任务定义**：能否重新定义问题？将分类变成生成？将监督变成自监督？
- **新数据模态**：能否引入新的数据源或模态？文本+图像？结构化+非结构化？
- **新场景/新设定**：能否将方法应用到未覆盖的场景？在线学习？few-shot？

### 维度 2：方法空间（Method Space）

搜索方向：
- **新模型架构**：架构上的创新（注意力机制变体、图结构变体等）
- **新目标函数**：能否设计更好的训练目标？
- **新优化策略**：能否改进优化过程？
- **新表示学习**：能否学到更好的表示？

### 维度 3：知识迁移空间（Knowledge Transfer）

搜索方向：
- **跨领域方法迁移**：A 领域有效的方法能否用到 B 领域？
- **理论整合**：能否将不同理论框架统一？
- **跨学科启发**：物理学/生物学/经济学中的概念能否迁移？

### 维度 4：效率空间（Efficiency Space）

搜索方向：
- **计算效率**：更少的 FLOPs、更快的推理
- **样本效率**：更少的标注数据、更好的数据利用
- **内存效率**：更小的模型、更低的内存占用

### 维度 5：可靠性空间（Reliability Space）

搜索方向：
- **鲁棒性**：对噪声、对抗攻击、分布偏移的抵抗力
- **泛化性**：跨数据集、跨领域的泛化能力
- **可解释性**：为黑盒模型提供解释

### 维度 6：规模空间（Scaling Space）

搜索方向：
- **缩放定律**：方法是否有可预测的缩放行为？
- **大规模训练**：能否扩展到更大数据/模型？
- **基础模型适配**：能否利用已有的基础模型？

---

## 第三部分：创新形成路径（Innovation Genesis）

> 论文创新产生机制图：创新不是凭空产生，而是通过特定路径从压力点转化为假设。

对每个识别到的压力点，尝试以下四条创新形成路径：

### 路径 1：问题重构（Problem Reframing）

- 重新定义问题的边界、输入、输出、评估标准
- 问：如果我们换一种方式理解这个问题，答案会不同吗？
- 例："因果发现" → "因果排序 + 局部发现"

### 路径 2：方法混合（Method Hybridization）

- 将从未被组合过的方法家族组合在一起
- 直接利用知识图谱中的**聚类间空白**
- 例：基于约束的方法 + 基于分数的方法 → 混合方法

### 路径 3：视角转换（Perspective Shift）

- 从完全不同的角度看同一个问题
- 引入其他学科的概念框架
- 例：用信息论视角看图结构学习 → 最小描述长度原则

### 路径 4：假设松弛（Assumption Relaxation）

- 去掉或放宽一个关键假设，看会发生什么
- 直接利用 research-gap-finder 的假设松弛分析
- 例：去掉 i.i.d. 假设 → 时序因果发现

---

## 第四部分：已发表创新点排除（Novelty Filter）

**这是本技能最关键的步骤。**

对每个候选创新点，执行以下排除检查：

### 精确排除

1. **标题匹配**：在知识图谱中搜索是否有论文的标题/摘要直接描述了相同的创新
2. **方法匹配**：检查是否有论文已经实现了几乎相同的技术方案
3. **同期竞争**：搜索最近 6 个月的 arXiv / OpenReview 预印本，检查是否有竞争工作

### 模糊排除

4. **思路相似度**：即使具体方法不同，核心思路是否已被他人探索？
5. **换皮检测**：是否只是对已有方法的"包装"而非实质性创新？

### 排除后标注

对每个候选创新点标注：
- **🟢 NOVEL**：未发现相同或高度相似的已发表工作
- **🟡 PARTIALLY_EXPLORED**：有相关但不相同的工作存在（需要差异化论证）
- **🔴 ALREADY_PUBLISHED**：已有高度相似的发表工作（排除）

---

## 第五部分：候选创新点评分与排序

### 评分维度

| 维度 | 权重 | 说明 |
|------|------|------|
| novelty | 25% | 创新程度（排除已发表后的剩余新颖性） |
| feasibility | 25% | 可实现性（用现有工具/数据/算力能否做？） |
| impact | 20% | 潜在影响力（解决的问题有多重要？） |
| story | 15% | 故事性（能否讲出一个令人信服的 motivation？） |
| competition_window | 15% | 竞争窗口（还有多少时间窗口？6 个月内会被抢吗？） |

### 综合得分

`idea_score = novelty × 0.25 + feasibility × 0.25 + impact × 0.20 + story × 0.15 + competition_window × 0.15`

---

# English Instructions

## Part 1: Five Innovation Trigger Sources (Pressure Analysis)

> Top-venue innovations are rarely invented from nothing — they are **forced out** by pressures and gaps.

Analyze the following five pressure sources from the knowledge graph and gap analysis:

### Trigger 1: Performance Plateau
- Which method families show **stagnating** performance on standard benchmarks?
- Signal: marginal improvements (<1%) in recent 2 years
- Root cause: model capacity? data quality? objective function?

### Trigger 2: Theory Gap
- Which methods "work but nobody knows why"?
- Signal: strong empirical results but no theoretical analysis or convergence proof
- Opportunity: provide theoretical explanation for existing empirical results

### Trigger 3: Assumption Mismatch
- Which key assumptions are **systematically violated** in real applications?
- Directly leverage assumption relaxation analysis from research-gap-finder
- What happens if the assumption is dropped?

### Trigger 4: New Environment
- Are there emerging data modalities, application domains, or task types not covered by existing methods?
- Signal: new datasets appeared but no tailored methods exist
- Can existing methods transfer? What are the fundamental barriers?

### Trigger 5: Compute Constraint
- Are SOTA methods becoming prohibitively expensive?
- Signal: exponential training cost growth vs. strict deployment resource limits
- Can we achieve 90% performance at 1/10 the compute?

## Part 2: Six-Dimensional Idea Space Search

Search systematically across:

1. **Problem Space**: New task definition / new data modality / new setting
2. **Method Space**: New architecture / new objective / new optimization / new representation
3. **Knowledge Transfer**: Cross-domain transfer / theory integration / interdisciplinary inspiration
4. **Efficiency Space**: Compute / sample / memory efficiency
5. **Reliability Space**: Robustness / generalization / interpretability
6. **Scaling Space**: Scaling laws / large-scale training / foundation model adaptation

## Part 3: Innovation Genesis Pathways

For each identified pressure point, attempt four innovation formation paths:

1. **Problem Reframing**: Redefine boundaries, inputs, outputs, evaluation criteria
2. **Method Hybridization**: Combine method families that have never been combined (use cluster gaps from knowledge graph)
3. **Perspective Shift**: Apply a completely different conceptual framework to the same problem
4. **Assumption Relaxation**: Drop or weaken a key assumption and examine what happens

## Part 4: Novelty Filter (Critical Step)

For each candidate innovation:

**Exact exclusion**:
1. Title/abstract match in knowledge graph
2. Method match: has nearly identical technical approach been published?
3. Concurrent competition: check recent 6 months on arXiv / OpenReview

**Fuzzy exclusion**:
4. Idea similarity: even if method differs, has the core insight been explored?
5. Reskin detection: is this just repackaging an existing method?

**Label each candidate**:
- 🟢 **NOVEL**: No identical or highly similar published work found
- 🟡 **PARTIALLY_EXPLORED**: Related but distinct work exists (differentiation needed)
- 🔴 **ALREADY_PUBLISHED**: Highly similar work exists (exclude)

## Part 5: Scoring and Ranking

| Dimension | Weight | Description |
|-----------|--------|-------------|
| novelty | 25% | Post-filter novelty level |
| feasibility | 25% | Can it be done with available tools/data/compute? |
| impact | 20% | How important is the problem being solved? |
| story | 15% | Can a compelling motivation be articulated? |
| competition_window | 15% | Time window before competitors arrive |

Score: `idea_score = novelty × 0.25 + feasibility × 0.25 + impact × 0.20 + story × 0.15 + competition_window × 0.15`

---

# Structured Output

```yaml
model_used:
  provider: "<openai | google | anthropic | local | none>"
  name: "<exact model id or none>"
  execution_path: "<direct | codex-cli | local_llm | tool_only>"
idea_generation:
  pressure_analysis:
    - trigger: "<performance_plateau | theory_gap | assumption_mismatch | new_environment | compute_constraint>"
      description: "<what pressure exists>"
      severity: <1-10>
      affected_methods: ["<method family>"]
      innovation_direction: "<where this pressure points>"

  candidates:
    - id: "<unique_id>"
      title: "<one-line innovation description>"
      trigger_source: "<which of the 5 triggers>"
      idea_space_dimension: "<problem | method | knowledge_transfer | efficiency | reliability | scaling>"
      genesis_pathway: "<problem_reframing | method_hybridization | perspective_shift | assumption_relaxation>"
      description: "<2-3 sentence description of the innovation>"
      mechanism: "<how it works, technically>"
      novelty_status: "<NOVEL | PARTIALLY_EXPLORED | ALREADY_PUBLISHED>"
      similar_work:
        - paper: "<title>"
          difference: "<how this idea differs>"
      scores:
        novelty: <0-10>
        feasibility: <0-10>
        impact: <0-10>
        story: <0-10>
        competition_window: <0-10>
      idea_score: <0-10>
      recommended_next_step: "<what to do if human selects this idea>"

  summary:
    total_candidates: <N>
    novel_candidates: <count where NOVEL>
    top_candidate: "<id>"
    dominant_trigger: "<most common trigger source>"
    dominant_dimension: "<most productive idea space dimension>"

  delegation_request:
    enabled: <true | false>
    target: "<none | codex-cli>"
    task_type: "<idea-synthesis | candidate-refinement | novelty-argument-pack | selected-idea-deepening>"
    prompt_template: "references/codex-worker-prompt.md"
    output_schema: "references/codex-output-schema.json"
    output_path: "<artifact path>"

  delegation_result:
    backend: "<none | codex-cli>"
    status: "<not_run | success | partial | failed>"
    summary: "<one-line result summary>"
    output_path: "<artifact path>"

  human_prompt: |
    以上是 AI 系统性搜索后发现的候选创新点。
    请注意：
    - 🟢 标记的方向经检索未发现高度相似的已发表工作
    - 🟡 标记的方向有相关工作，需要明确差异化
    - AI 无法判断一个想法是否真正"好"——这需要你的领域直觉
    - 你可以选择一个候选点深化，也可以基于这些启发提出全新想法

    The above candidates were found through systematic search of the innovation space.
    Note:
    - 🟢 candidates have no highly similar published work found
    - 🟡 candidates have related work and need differentiation
    - AI cannot judge whether an idea is truly "good" — that requires your domain intuition
    - You may select a candidate to develop, or use these as inspiration for an entirely new idea
```

> **Pipeline hint:** This skill sits between `research-gap-finder` and `topic-assessor` in the Research OS pipeline. It transforms abstract research gaps into concrete, actionable innovation candidates. The `novelty_status` field is critical — it prevents the human researcher from unknowingly pursuing already-published ideas. After human selection, the chosen idea feeds into `topic-assessor` for survival-rate evaluation.

## Codex Worker Handoff

当 `delegation_request.target == "codex-cli"` 时：

1. 用 `references/codex-worker-prompt.md` 生成 worker prompt
2. 用 `references/codex-output-schema.json` 约束最终输出
3. 通过共享 runner 调用：
   - `../research-os-1.0.0/scripts/run-codex-worker.sh`
4. 将 worker 输出合并回 `candidates`、`summary` 和 `delegation_result`
5. 若 worker 仅得到局部证据，必须明确标注 `partial`，不要伪装成完整 novelty 结论
