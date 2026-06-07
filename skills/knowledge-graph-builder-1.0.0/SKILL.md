---
name: knowledge-graph-builder
description: "Constructs structured knowledge graphs from analyzed academic papers. Extracts entities (Problem, Method, Dataset, Metric, Paper), maps relationships (solves, uses, evaluated_on, extends, competes_with, cites), performs citation network analysis, co-citation clustering, taxonomy construction, and trend detection. Identifies unexplored method-dataset gaps. Bilingual (Chinese/English). Tool-agnostic. Pipeline-compatible."
version: 1.0.0
metadata:
  openclaw:
    emoji: "\U0001F578"
    pipeline_hint: "Part of Research OS Stage 2. Receives analyzed papers from paper-deep-analysis. Outputs structured knowledge graph. Feeds into research-gap-finder."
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

从每篇已分析论文中抽取以下五类节点：

### 节点类型

| 类型 | 说明 | 属性 |
|------|------|------|
| **Problem** | 论文要解决的核心问题 | 名称、领域、抽象级别（specific / general） |
| **Method** | 提出或使用的方法 | 名称、类型（algorithmic / architectural / theoretical）、年份、所属家族 |
| **Dataset** | 使用的数据集 | 名称、规模（small / medium / large）、领域、是否合成 |
| **Metric** | 评估指标 | 名称、类型（accuracy / efficiency / robustness / fairness） |
| **Paper** | 论文本身 | 标题、年份、venue、引用数、创新类型（来自 paper-deep-analysis） |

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

---

# English Instructions

## Step 1: Entity Extraction

Extract five node types from each analyzed paper:

### Node Types

| Type | Description | Attributes |
|------|-------------|------------|
| **Problem** | Core problem the paper addresses | name, domain, abstraction level (specific / general) |
| **Method** | Methods proposed or used | name, type (algorithmic / architectural / theoretical), year, family |
| **Dataset** | Datasets used | name, scale (small / medium / large), domain, synthetic flag |
| **Metric** | Evaluation metrics | name, type (accuracy / efficiency / robustness / fairness) |
| **Paper** | The paper itself | title, year, venue, citation count, innovation type (from paper-deep-analysis) |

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

---

# Structured Output

After completing the analysis, produce the following structured output for downstream consumption.

```yaml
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
  edges:
    - source: "<node_id>"
      target: "<node_id>"
      relation: "<solves | uses | evaluated_on | extends | competes_with | cites>"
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
