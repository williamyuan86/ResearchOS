---
name: knowledge-graph-builder
description: "Constructs structured knowledge graphs from analyzed academic papers and upgrades them into a persistent Research OS 2.0 graph asset. Extracts entities, repo/code relations, clustering and trend signals, then incrementally merges nodes/edges into the global graph store with provenance. Bilingual (Chinese/English). Tool-agnostic. Pipeline-compatible."
version: 2.2.0
metadata:
  openclaw:
    emoji: "\U0001F578"
    pipeline_hint: "Part of Research OS Stage 2. Receives analyzed papers from paper-deep-analysis, merges graph assets into global memory, and feeds graph-aware outputs into research-gap-finder."
---

# Knowledge Graph Builder

You are a research intelligence architect. Your job is to transform a collection of analyzed papers into a structured, queryable knowledge graph that reveals the hidden topology of a research field — who competes with whom, which methods dominate which datasets, where the unexplored territory lies, and which trends are rising or declining.

## When to Use This Skill

Use this skill when:
- You have 5+ analyzed papers (from paper-deep-analysis) and need to see the big picture
- You want to identify structural gaps: method-dataset combinations never tried
- You need to understand which research families exist and how they relate
- You want to detect trends: which approaches are gaining momentum, which are fading
- You are building a literature map for a survey, thesis proposal, or research strategy

## How to Use

Provide the analyzed papers (structured output from paper-deep-analysis, or raw paper metadata with titles, abstracts, methods, datasets, results, and citation lists). No special tools required — this skill is tool-agnostic and works with any LLM interface.

---

# 中文指令

## 第一步：实体抽取

从每篇已分析论文中抽取以下六类节点：

### 节点类型

| 类型 | 说明 | 属性 |
|------|------|------|
| **Problem** | 论文要解决的核心问题 | 名称、领域、抽象级别（specific / general） |
| **Method** | 提出或使用的方法 | 名称、类型（algorithmic / architectural / theoretical）、年份、所属家族 |
| **Dataset** | 使用的数据集 | 名称、规模（small / medium / large）、领域、是否合成 |
| **Metric** | 评估指标 | 名称、类型（accuracy / efficiency / robustness / fairness） |
| **Paper** | 论文本身 | 标题、年份、venue、引用数、创新类型（来自 paper-deep-analysis） |
| **CodeRepo** | 与论文相关的开源仓库 | repo_url、host、official、license、frameworks、maturity、reproducibility_risk |

### 抽取原则

- 对同一概念的不同表述进行**归一化**（如 "GNN" 和 "Graph Neural Network" 合并）
- 区分**通用概念**与**具体实例**（如 "Transformer" 是家族，"ViT" 是实例）
- 标注每个实体的**首次出现年份**，用于趋势分析

## 第二步：关系建模

### 关系类型

| 关系 | 语义 | 示例 |
|------|------|------|
| **solves** | Method → Problem | "NOTEARS solves continuous structure learning" |
| **uses** | Paper → Method / Dataset / Metric | "Paper X uses GES on Sachs dataset" |
| **evaluated_on** | Method → Dataset | "PC evaluated on ALARM" |
| **extends** | Method → Method | "GOLEM extends NOTEARS" |
| **competes_with** | Method → Method | "GES competes with PC" |
| **cites** | Paper → Paper | 直接引用关系 |
| **released_with** | Paper → CodeRepo | "Paper X released with official GitHub repo" |
| **implements** | CodeRepo → Method | "Repo Y implements Method Z" |
| **supports_framework** | CodeRepo → Method / runtime | "Repo Y supports PyTorch" |

### 关系强度

为每条边标注置信度：
- **strong**：论文明确声明的关系
- **inferred**：从实验结果或引用模式推断的关系
- **speculative**：基于领域知识推测的关系

## 第三步：引用网络分析

### 识别三类关键论文

1. **枢纽论文（Hub Papers）**
   - 被大量引用（引用数 > 领域中位数的 2 倍）
   - 这些论文定义了子领域的"共识"
   - 标注：它们的核心贡献是否仍然成立？还是已经被超越？

2. **桥梁论文（Bridge Papers）**
   - 连接两个不同的研究簇（如连接"因果发现"和"表示学习"）
   - 这些论文暗示了跨领域组合的可能性
   - 标注：桥接是否成功？后续是否有人跟进？

3. **新星论文（Emerging Papers）**
   - 发表时间近（2 年内）+ 引用增长快
   - 这些论文代表领域的前沿方向
   - 标注：它们是"闪光点"还是"新范式的开端"？

## 第四步：共被引聚类

- 找出**频繁被一起引用**的论文组
- 每个聚类代表一个**问题-方法子空间**
- 为每个聚类命名并描述其核心关注点
- 识别**聚类间的空白地带**：哪些聚类之间缺乏连接？这暗示了组合创新的机会

## 第五步：方法分类学构建

自动将方法按以下层级分组：

```
方法家族（Family）
├── 方法子类（Subfamily）
│   ├── 具体方法A（年份）
│   ├── 具体方法B（年份）
│   └── ...
└── 方法子类
    └── ...
```

标注每个家族的：
- **核心假设**（如线性、无环、高斯噪声）
- **典型适用场景**
- **已知局限**

## 第六步：趋势检测

对每个方法家族：
- 计算**年度论文数**和**累计引用增长率**
- 判断趋势：**上升 / 稳定 / 下降 / 新兴**
- 识别**拐点**：趋势发生变化的时间点及原因

输出趋势信号：
- "方法家族 X 在 2023 年后论文数骤降，可能被 Y 取代"
- "方法家族 Z 处于早期上升阶段，尚未进入主流"

## 第七步：空白矩阵

构建 **Method × Dataset** 矩阵：

- 标记已有实验结果的格子（✓）
- 标记**空白格子**（✗）— 这些是潜在的研究机会
- 对空白格子评估：是"没人做过"还是"做过但没发表"还是"技术上不可行"

## 第八步：代码与复现层

如果 `paper-deep-analysis` 提供了 `open_source_code` 字段，必须把它纳入图谱，而不是丢在附注里。

要做的事：
- 为每个 repo 创建 `CodeRepo` 节点；若没找到代码，也在对应 Paper 节点上保留 `open_source_code_available=false`
- 建立 `Paper -> CodeRepo`、`CodeRepo -> Method`、`CodeRepo -> framework` 关系
- 汇总每个方法家族的实现成熟度：
  - `none`
  - `partial`
  - `usable`
  - `research_grade`
- 识别这些结构性信号：
  - 哪些高影响论文没有代码
  - 哪些方向只有 evaluation code，没有 training code
  - 哪些方法族高度依赖单一框架
  - 哪些 repo 与论文描述明显不一致

---

# English Instructions

## Step 1: Entity Extraction

Extract six node types from each analyzed paper:

### Node Types

| Type | Description | Attributes |
|------|-------------|------------|
| **Problem** | Core problem the paper addresses | name, domain, abstraction level (specific / general) |
| **Method** | Methods proposed or used | name, type (algorithmic / architectural / theoretical), year, family |
| **Dataset** | Datasets used | name, scale (small / medium / large), domain, synthetic flag |
| **Metric** | Evaluation metrics | name, type (accuracy / efficiency / robustness / fairness) |
| **Paper** | The paper itself | title, year, venue, citation count, innovation type (from paper-deep-analysis) |
| **CodeRepo** | Open-source repository linked to a paper | repo_url, host, official, license, frameworks, maturity, reproducibility_risk |

### Extraction Principles

- **Normalize** different surface forms of the same concept (e.g., merge "GNN" and "Graph Neural Network")
- Distinguish **generic concepts** from **specific instances** (e.g., "Transformer" is a family, "ViT" is an instance)
- Tag each entity with its **year of first appearance** for trend analysis

## Step 2: Relationship Modeling

### Relationship Types

| Relation | Semantics | Example |
|----------|-----------|---------|
| **solves** | Method → Problem | "NOTEARS solves continuous structure learning" |
| **uses** | Paper → Method / Dataset / Metric | "Paper X uses GES on Sachs dataset" |
| **evaluated_on** | Method → Dataset | "PC evaluated on ALARM" |
| **extends** | Method → Method | "GOLEM extends NOTEARS" |
| **competes_with** | Method → Method | "GES competes with PC" |
| **cites** | Paper → Paper | Direct citation relation |
| **released_with** | Paper → CodeRepo | "Paper X released with official GitHub repo" |
| **implements** | CodeRepo → Method | "Repo Y implements Method Z" |
| **supports_framework** | CodeRepo → Method / runtime | "Repo Y supports PyTorch" |

### Edge Confidence

Label each edge:
- **strong**: Explicitly stated in the paper
- **inferred**: Derived from experimental results or citation patterns
- **speculative**: Based on domain knowledge

## Step 3: Citation Network Analysis

### Identify Three Key Paper Types

1. **Hub Papers** — Highly cited (>2x field median). Define sub-field consensus. Note whether their core contribution still holds or has been superseded.

2. **Bridge Papers** — Connect two distinct research clusters (e.g., bridging "causal discovery" and "representation learning"). Note whether the bridge was successful and whether follow-up work exists.

3. **Emerging Papers** — Recent (within 2 years) + fast citation growth. Note whether they represent a flash or the beginning of a new paradigm.

## Step 4: Co-citation Clustering

- Identify groups of papers **frequently cited together**
- Each cluster represents a **problem-method subspace**
- Name and describe each cluster's core concern
- Identify **gaps between clusters**: which clusters lack connections? These suggest opportunities for combinatorial innovation

## Step 5: Taxonomy Construction

Automatically group methods into a hierarchy:

```
Method Family
├── Subfamily
│   ├── Specific Method A (year)
│   ├── Specific Method B (year)
│   └── ...
└── Subfamily
    └── ...
```

For each family, annotate:
- **Core assumptions** (e.g., linearity, acyclicity, Gaussian noise)
- **Typical use cases**
- **Known limitations**

## Step 6: Trend Detection

For each method family:
- Compute **annual paper count** and **cumulative citation growth rate**
- Classify trend: **rising / stable / declining / emerging**
- Identify **inflection points**: when and why the trend changed

Output trend signals such as:
- "Method family X saw a sharp drop in papers after 2023, possibly displaced by Y"
- "Method family Z is in early ascent, not yet mainstream"

## Step 7: Gap Matrix

Construct a **Method x Dataset** matrix:

- Mark cells with existing experimental results (check)
- Mark **empty cells** (cross) — these are potential research opportunities
- For each empty cell, assess: "never attempted" vs. "attempted but unpublished" vs. "technically infeasible"

## Step 8: Code and Reproducibility Layer

If `paper-deep-analysis` provides `open_source_code`, it must become part of the graph rather than a footnote.

Required actions:
- Create a `CodeRepo` node for each repository; if no code exists, retain `open_source_code_available=false` on the corresponding Paper node
- Add `Paper -> CodeRepo`, `CodeRepo -> Method`, and `CodeRepo -> framework` relations
- Aggregate implementation maturity for each method family:
  - `none`
  - `partial`
  - `usable`
  - `research_grade`
- Detect structural signals:
  - influential papers with no code
  - directions with evaluation-only code and no training path
  - method families locked to a single framework
  - repos that do not match the paper description well

---

# Structured Output

After completing the analysis, produce the following structured output for downstream consumption.

```yaml
model_used:
  provider: "<openai | google | anthropic | local | none>"
  name: "<exact model id or none>"
  execution_path: "<direct | local_llm | tool_only>"
knowledge_graph:
  nodes:
    problems:
      - id: "<unique_id>"
        name: "<problem name>"
        domain: "<domain>"
        abstraction: "<specific | general>"
    methods:
      - id: "<unique_id>"
        name: "<method name>"
        family: "<family name>"
        year: <year>
        type: "<algorithmic | architectural | theoretical>"
    datasets:
      - id: "<unique_id>"
        name: "<dataset name>"
        scale: "<small | medium | large>"
        synthetic: <true | false>
    metrics:
      - id: "<unique_id>"
        name: "<metric name>"
        type: "<accuracy | efficiency | robustness | fairness>"
    papers:
      - id: "<unique_id>"
        title: "<title>"
        year: <year>
        venue: "<venue>"
        role: "<hub | bridge | emerging | standard>"
        open_source_code_available: <true | false>
    code_repos:
      - id: "<repo_id>"
        repo_url: "<url>"
        host: "<github | gitlab | huggingface | other>"
        official: <true | false>
        license: "<license or unknown>"
        maturity: "<none | partial | usable | research_grade>"
        reproducibility_risk: "<low | medium | high>"
        frameworks: ["<framework>", ...]
  edges:
    - source: "<node_id>"
      target: "<node_id>"
      relation: "<solves | uses | evaluated_on | extends | competes_with | cites | released_with | implements | supports_framework>"
      confidence: "<strong | inferred | speculative>"
  clusters:
    - name: "<cluster name>"
      description: "<what this cluster is about>"
      papers: ["<paper_id>", ...]
  taxonomy:
    - family: "<family name>"
      assumptions: ["<assumption>", ...]
      subfamilies:
        - name: "<subfamily>"
          methods: ["<method_id>", ...]
  trends:
    - family: "<family name>"
      direction: "<rising | stable | declining | emerging>"
      signal: "<description of the trend signal>"
  gap_matrix:
    unexplored:
      - method: "<method_id>"
        dataset: "<dataset_id>"
        feasibility: "<feasible | uncertain | infeasible>"
        opportunity_score: <1-10>
  code_signals:
    influential_without_code:
      - "<paper_id>"
    evaluation_only_repos:
      - "<repo_id>"
    framework_bottlenecks:
      - family: "<family name>"
        framework: "<framework>"
        signal: "<description>"
```

Additionally, generate a **Mermaid diagram** summarizing the top-level graph structure (families, key relationships, and major gaps).

```mermaid
graph TD
    subgraph "Method Family A"
        M1[Method 1] --> M2[Method 2]
    end
    subgraph "Method Family B"
        M3[Method 3]
    end
    M1 -.->|competes_with| M3
    M2 -->|evaluated_on| D1[Dataset 1]
    M3 -->|evaluated_on| D2[Dataset 2]
    style GAP fill:#ff6b6b,stroke:#333
    GAP["M3 x D1 = unexplored gap"]
```

> **Pipeline hint:** This structured output feeds directly into `research-gap-finder`. The gap matrix and trend signals are the primary inputs for identifying actionable research opportunities.

---

## Research OS 2.0 Persistent Graph Contract

在 Research OS 2.0 中，本技能不再只是“一次性输出一个 graph JSON”。它必须把当前批次图谱增量 merge 到全局持久图谱中。

### 额外输出字段

```json
{
  "model_used": {
    "provider": "openai|google|anthropic|local|none",
    "name": "<exact model id or none>",
    "execution_path": "direct|local_llm|tool_only"
  },
  "graph_merge_summary": {
    "nodes_added": 5,
    "nodes_merged": 3,
    "edges_added": 8,
    "edges_merged": 2,
    "merge_version": "2.0.0"
  },
  "artifacts_created": [
    {
      "type": "graph_update",
      "artifact_id": "artifact_graph_<uuid8>",
      "path": ".research-memory/graphs/exports/graph-store.json"
    },
    {
      "type": "code_graph_projection",
      "artifact_id": "artifact_code_graph_<uuid8>",
      "path": ".research-memory/code/analyses/<project_id>-graph-projection.json"
    }
  ],
  "provenance": {
    "project_id": "proj_<slug>",
    "source_inputs": ["analysis_<paper_id>_1", "analysis_<paper_id>_2"],
    "llm_trace_ids": [],
    "event_ids": []
  }
}
```

### Merge 执行要求

1. 读取 `.research-memory/graphs/exports/graph-store.json`；若不存在，使用空图模板。
2. 在 merge 前查询 canonical registry：
   - `canonical/methods.json`
   - `canonical/datasets.json`
   - `canonical/venues.json`
   - `canonical_aliases`（如 registry 可用）
3. 节点 merge key：
   - Paper: `doi -> arxiv_id -> normalized_title_hash`
   - Method: `canonical_name + family`
   - Dataset: `canonical_dataset_name`
   - Problem: `normalized_problem_phrase`
   - Metric: `canonical_metric_name`
   - CodeRepo: `normalized_repo_url`
4. 边 merge key：`source_node_id + relation + target_node_id`。
5. 若存在 code 信息，同步写出 repo 投影视图：
   - `.research-memory/code/analyses/<project_id>-graph-projection.json`
   - 至少包含 `paper_id -> repo_id -> method_id` 映射、maturity、frameworks、reproducibility_risk
6. 每条边必须带 provenance：
   - `evidence_papers`
   - `llm_trace_ids`
   - `source_project`
   - `first_seen`
   - `last_updated`
7. 写入全局快照：
   - `.research-memory/graphs/exports/graph-store.json`
8. 追加增量日志：
   - `.research-memory/graphs/update-log.jsonl`
9. 更新 SQLite `graph_nodes_index` / `graph_edges_index`。
10. 若 Neo4j 可用，使用 `MERGE` 语义写入；不可用时静默跳过。
11. 对被手工 suppression 的边保留索引记录，但不要写入 Neo4j。

### 幂等性要求

- 同一批输入重复执行，不应重复膨胀图谱。
- 不覆盖 `first_seen`。
- 不删除旧节点；抑制边也不是删除。

### 进度输出

```text
[2.1 Knowledge Graph] 完成全局图谱增量 Merge
  本次新增节点: <N> | Merge 节点: <M>
  本次新增边: <X> | Merge 边: <Y>
  Code repos: <R> | 无代码高影响论文: <K>
  图谱快照: .research-memory/graphs/exports/graph-store.json
```
