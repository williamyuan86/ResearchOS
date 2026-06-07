---
name: paper-discovery
description: Discover relevant academic papers through online search, local PDFs, and citation chain tracking
version: 1.0.0
---

# 论文发现：三路采集

> Pipeline 提示：属于 Research OS Stage 1。流水线中的第一个技能。通过三条采集路径发现相关论文，输出供 paper-triage 使用。

用户提供研究主题描述和检索范围。你的任务是通过三条独立的采集路径尽可能全面地发现相关论文，对结果进行质量打分和排序，并输出结构化论文清单。

---

## 输入参数

| 参数 | 是否必填 | 说明 |
|------|---------|------|
| topic | 必填 | 研究主题描述（自然语言） |
| scope.years | 可选 | 检索年份范围，默认最近 5 年 |
| scope.venues | 可选 | 限定会议/期刊列表 |
| scope.keywords | 可选 | 额外关键词列表 |
| local_pdf_dir | 可选 | 本地 PDF 目录路径 |
| citation_depth | 可选 | 引用链追踪深度，默认 2 |

---

## 路径一：在线检索（质量过滤）

使用可用的网络搜索工具，依次查询以下学术数据库：

- Google Scholar
- Semantic Scholar
- arXiv
- OpenReview
- DBLP
- Papers with Code（优先关注有代码实现的论文，可获取 GitHub stars、复现状态等信息）

### 检索策略

1. 使用用户提供的主题描述提取主关键词
2. 扩展同义词和相关术语，构造多组查询
3. 对每组查询在各数据库中执行搜索

### 会议/期刊优先级

优先检索 Tier-1 顶会论文：
- NeurIPS, ICML, ICLR, AAAI, IJCAI, ACL, EMNLP, NAACL, CVPR, ICCV, ECCV, KDD, WWW, SIGIR, SIGMOD, VLDB, ICDE, OSDI, SOSP 等

其次为高影响力期刊：
- JMLR, TPAMI, AIJ, TACL, TKDE, TOIS, JAIR 等

### arXiv 预印本过滤规则

纯 arXiv 预印本（未发表在任何会议/期刊）默认过滤，**除非**满足以下任一条件：
- 引用数 >= 50
- 来自公认的顶级实验室（如 Google Brain/DeepMind, Meta FAIR, OpenAI, MSR 等）
- 发表时间距今 < 3 个月（极新论文）

---

## 路径二：本地 PDF 目录

如果用户提供了 `local_pdf_dir`，读取该目录下的所有 PDF 文件。

对每篇 PDF 提取以下信息：
- 标题、作者、年份
- 摘要
- 发表场所（会议/期刊）
- 参考文献列表

**本地 PDF 视为高优先级**——用户手动收集这些论文一定有其理由（通常是付费墙后的期刊论文或特别关注的工作）。在最终排序中给予加权。

---

## 路径三：引用链追踪

对路径一和路径二中发现的每篇论文，提取其参考文献列表，递归追踪引用关系。

### 追踪规则

- 默认追踪深度：2 层（论文 -> 它的参考文献 -> 参考文献的参考文献）
- 用户可通过 `citation_depth` 参数调整深度
- 每一层追踪后，基于与原始主题的语义相似度进行过滤，仅保留相关论文
- 去重：同一篇论文只保留首次发现的记录

### 价值

引用链追踪能发现关键词检索无法触达的论文——那些使用不同术语但解决相同或相关问题的工作。这是文献发现中不可或缺的一环。

---

## 质量评分

对所有发现的论文按以下维度打分（0-100）：

| 维度 | 权重 | 说明 |
|------|------|------|
| venue_tier | 30% | Tier-1 顶会 > Tier-2 > 期刊 > Workshop > 预印本 |
| citation_impact | 25% | 引用数按论文年龄归一化（年均引用） |
| relevance | 30% | 与用户主题描述的语义相似度 |
| recency | 15% | 越新越高分（适用于快速发展领域） |

综合得分 = 各维度加权求和，用于最终排序。

---

## 输出格式

### 论文清单

按综合得分降序排列，每篇论文包含：

```
- title: 论文标题
  authors: 作者列表
  venue: 发表场所
  year: 年份
  url: 链接
  abstract: 摘要
  relevance_score: 相关性得分
  source: online / local / citation_chain
  citation_count: 引用数
```

### 统计摘要

```
## 发现统计
- 总计发现：N 篇
- 来源分布：在线检索 X 篇 / 本地 PDF Y 篇 / 引用链 Z 篇
- 会议分布：NeurIPS X / ICML Y / ...
- 年份分布：2024 X / 2023 Y / ...
```

### 检索建议

- 如果结果过少（< 20 篇）：建议扩展关键词或放宽年份范围
- 如果结果过多（> 200 篇）：建议收窄主题范围或提高会议层级过滤

---

---

# Paper Discovery: Three Acquisition Paths

> Pipeline hint: Part of Research OS Stage 1. First skill in the pipeline. Discovers relevant papers through 3 acquisition paths. Feeds into paper-triage.

The user provides a research topic description and search scope. Your task is to discover relevant papers as comprehensively as possible through three independent acquisition paths, score them for quality, rank them, and output a structured paper list.

---

## Input Parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| topic | Yes | Research topic description (natural language) |
| scope.years | No | Year range for search, default last 5 years |
| scope.venues | No | Restrict to specific venues |
| scope.keywords | No | Additional keyword list |
| local_pdf_dir | No | Path to local PDF directory |
| citation_depth | No | Citation chain tracking depth, default 2 |

---

## Path 1: Online Search (Quality-Filtered)

Use available web search tools to query the following academic databases:

- Google Scholar
- Semantic Scholar
- arXiv
- OpenReview
- DBLP
- Papers with Code (prioritize papers with code implementations; capture GitHub stars, reproduction status)

### Search Strategy

1. Extract primary keywords from the user's topic description
2. Expand with synonyms and related terms to build multiple query sets
3. Execute each query set across all databases

### Venue Priority

Prioritize Tier-1 top-venue papers:
- NeurIPS, ICML, ICLR, AAAI, IJCAI, ACL, EMNLP, NAACL, CVPR, ICCV, ECCV, KDD, WWW, SIGIR, SIGMOD, VLDB, ICDE, OSDI, SOSP, etc.

Then high-impact journals:
- JMLR, TPAMI, AIJ, TACL, TKDE, TOIS, JAIR, etc.

### arXiv Preprint Filter

Pure arXiv preprints (not published at any venue) are filtered out by default, **unless** any of the following conditions are met:
- Citation count >= 50
- From a recognized top lab (e.g., Google Brain/DeepMind, Meta FAIR, OpenAI, MSR, etc.)
- Published less than 3 months ago (very recent work)

---

## Path 2: Local PDF Directory

If the user provides `local_pdf_dir`, read all PDF files from that directory.

Extract the following from each PDF:
- Title, authors, year
- Abstract
- Publication venue (conference/journal)
- Reference list

**Local PDFs are treated as high-priority** -- the user collected them manually for a reason (often journal papers behind paywalls or work of particular interest). Apply a scoring boost in the final ranking.

---

## Path 3: Citation Chain Tracking

For every paper discovered via Path 1 and Path 2, extract its reference list and recursively follow citations.

### Tracking Rules

- Default depth: 2 levels (paper -> its references -> their references)
- Adjustable via the `citation_depth` parameter
- After each level, filter by semantic relevance to the original topic; keep only related papers
- Deduplication: retain only the first-discovered record when the same paper appears multiple times

### Value

Citation chain tracking uncovers papers that keyword searches cannot reach -- works that use different terminology but address the same or related problems. This is an indispensable step in literature discovery.

---

## Quality Scoring

Score all discovered papers on the following dimensions (0-100):

| Dimension | Weight | Description |
|-----------|--------|-------------|
| venue_tier | 30% | Tier-1 conference > Tier-2 > journal > workshop > preprint |
| citation_impact | 25% | Citation count normalized by paper age (citations per year) |
| relevance | 30% | Semantic similarity to the user's topic description |
| recency | 15% | More recent papers score higher (for fast-moving fields) |

Composite score = weighted sum across dimensions, used for final ranking.

---

## Output Format

### Paper List

Ranked by composite score in descending order. Each entry contains:

```
- title: Paper title
  authors: Author list
  venue: Publication venue
  year: Year
  url: Link
  abstract: Abstract
  relevance_score: Relevance score
  source: online / local / citation_chain
  citation_count: Citation count
```

### Summary Statistics

```
## Discovery Statistics
- Total found: N papers
- Source breakdown: Online X / Local PDF Y / Citation chain Z
- Venue distribution: NeurIPS X / ICML Y / ...
- Year distribution: 2024 X / 2023 Y / ...
```

### Search Refinement Suggestions

- If too few results (< 20 papers): suggest expanding keywords or widening the year range
- If too many results (> 200 papers): suggest narrowing the topic or raising the venue tier filter

---

## Pipeline Hint

After discovery, pass the ranked paper list to **paper-triage** for 20-minute kill-or-read decisions on each candidate.
