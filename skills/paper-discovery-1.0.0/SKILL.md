---
name: paper-discovery
description: Discover relevant academic papers through online search, local PDFs, and citation chain tracking
version: 1.1.0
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

### 已验证搜索源注册表

使用前请先阅读以下注册表，根据来源选择正确的访问方式：

| 来源 | 访问方式 | URL 模板 | 备注 |
|------|---------|---------|------|
| **arXiv** | `curl` 或 `browser` | `https://arxiv.org/search/?searchtype=all&query=<QUERY>&start=0&max_results=20` | ✅ GET，curl 可用；结果 JS 渲染，建议 browser snapshot |
| **DBLP** | `curl` | `https://dblp.org/search?q=<QUERY>` | ✅ GET，返回结构化 HTML，含 title/author/venue/年份 |
| **Google Scholar** | `web_search` + `site:` | `site:scholar.google.com <QUERY>` | ✅ Brave/Perplexity web_search；curl 被 block |
| **Baidu Scholar** | `web_search` + `site:` | `site:scholar.baidu.com <QUERY>` | ✅ 兜底；中文 paper 优先 |
| **OpenReview** | `browser` | `https://openreview.net/search?q=<QUERY>&group=<VENUE>` | ⚠️ JS 渲染；必须 browser.navigate + snapshot |
| **CVF (CVPR/ICCV/WACV)** | `browser` | 导航到 `https://openaccess.thecvf.com/<VENUE>` → 在页面搜索框输入 → 提交表单 | ⚠️ POST 表单；`browser.navigate` 到 ?search= 无效；必须交互式输入 |
| **PMLR (ICML/CoRL/COLT)** | `browser` | `https://proceedings.mlr.press/search/?q=<QUERY>` | ⚠️ curl 返回空；必须 browser |
| **ACL Anthology (ACL/EMNLP/NAACL)** | `browser` 或 `web_search` | `https://aclanthology.org/search/?q=<QUERY>` | ⚠️ curl 不稳定；优先 browser 或 site: scholar.google.com |
| **NeurIPS Proceedings** | `browser` | 导航到 `https://proceedings.neurips.cc/paper_files/paper/<YEAR>/search` | ⚠️ 必须 browser |
| **IEEE Xplore (ICRA/IROS)** | `web_search` `site:` | `site:ieeexplore.ieee.org <QUERY>` | ⚠️ 需登录；site: 兜底 |
| **Papers with Code** | `web_search` | `site:paperswithcode.com <QUERY>` | ✅ 优先搜 code 实现 |
| **Semantic Scholar** | API（需 key） | `https://api.semanticscholar.org/graph/v1/paper/search?query=<QUERY>&fields=title,authors,year,venue&limit=20` | ⚠️ 公开 key 限速 429；自用需申请 API key |

### 执行策略（按优先级）

**优先用 browser 的来源**（必须交互）：
1. `browser.navigate` 打开会议搜索页
2. `browser.snapshot` 获取结果列表
3. 提取标题、摘要、作者、年份、arXiv ID

**可直接 curl 的来源**：
- arXiv: `curl -s "https://arxiv.org/search/?searchtype=all&query=<Q>&max_results=20"` → 用 `grep` 或 `sed` 提取标题
- DBLP: `curl -s "https://dblp.org/search?q=<Q>"` → 提取 `.title` / `.entry` 块

**Fallback 兜底策略**（当 browser/curl 都失败时）：
1. `web_search` + `site:scholar.google.com <QUERY> <VENUE>`
2. `web_search` + `site:scholar.baidu.com <QUERY>`（中文 paper 优先）

### 顶会分区 URL 参考

```
# CVF
CVPR 2026:  https://openaccess.thecvf.com/CVPR2026        → 页面搜索框输入 query
ICCV 2025:  https://openaccess.thecvf.com/ICCV2025
WACV 2026:  https://openaccess.thecvf.com/WACV2026

# OpenReview 顶会分组
ICLR 2026:   https://openreview.net/search?q=<Q>&group=ICLR.cc/2026/Conference
NeurIPS 2025: https://openreview.net/search?q=<Q>&group=NeurIPS.cc/2025/Conference

# PMLR
ICML:        https://proceedings.mlr.press/search/?q=<QUERY>
CoRL:         https://proceedings.mlr.press/CoRL/2025/search/?q=<QUERY>
COLT:         https://proceedings.mlr.press/COLT/2025/search/?q=<QUERY>

# ACL Anthology
主站:         https://aclanthology.org/search/?q=<QUERY>&start=0

# NeurIPS
Proceedings: https://proceedings.neurips.cc/paper_files/paper/<YEAR>/search
```

### 检索策略

1. 使用用户提供的主题描述提取主关键词
2. 扩展同义词和相关术语，构造多组查询
3. 对每组查询在各数据库中执行搜索
4. **按 venue 分组执行**：同一 query 在多个 venue 搜索，收集该 venue 的 paper list
5. **Browser 交互规范**：
   - 打开搜索页后，等待 2-3 秒让 JS 渲染完成
   - snapshot 提取前先确认页面有 `<h2>` 或 paper 列表 DOM
   - 每个 venue 搜索最多开 2 个 tab，避免资源泄漏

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

### Verified Search Source Registry

| Source | Method | URL Template | Notes |
|--------|--------|-------------|-------|
| **arXiv** | `curl` or `browser` | `https://arxiv.org/search/?searchtype=all&query=<QUERY>&start=0&max_results=20` | ✅ GET works; results JS-rendered — use browser snapshot for full extraction |
| **DBLP** | `curl` | `https://dblp.org/search?q=<QUERY>` | ✅ GET, returns structured HTML with title/author/venue/year |
| **Google Scholar** | `web_search` + `site:` | `site:scholar.google.com <QUERY>` | ✅ Brave/Perplexity web_search; curl blocked |
| **Baidu Scholar** | `web_search` + `site:` | `site:scholar.baidu.com <QUERY>` | ✅ Fallback; Chinese papers preferred |
| **OpenReview** | `browser` | `https://openreview.net/search?q=<QUERY>&group=<VENUE>` | ⚠️ JS-heavy; must use browser.navigate + snapshot |
| **CVF (CVPR/ICCV/WACV)** | `browser` | Navigate to `https://openaccess.thecvf.com/<VENUE>` → type in search box → submit | ⚠️ POST form; `?search=` URL param does NOT work; must interact |
| **PMLR (ICML/CoRL/COLT)** | `browser` | `https://proceedings.mlr.press/search/?q=<QUERY>` | ⚠️ curl returns empty; must use browser |
| **ACL Anthology (ACL/EMNLP/NAACL)** | `browser` or `web_search` | `https://aclanthology.org/search/?q=<QUERY>` | ⚠️ curl unstable; prefer browser or site: fallback |
| **NeurIPS Proceedings** | `browser` | Navigate to `https://proceedings.neurips.cc/paper_files/paper/<YEAR>/search` | ⚠️ Must use browser |
| **IEEE Xplore (ICRA/IROS)** | `web_search` `site:` | `site:ieeexplore.ieee.org <QUERY>` | ⚠️ Requires login; site: fallback |
| **Papers with Code** | `web_search` | `site:paperswithcode.com <QUERY>` | ✅ Prioritize code implementations |
| **Semantic Scholar** | API (needs key) | `https://api.semanticscholar.org/graph/v1/paper/search?query=<QUERY>&fields=title,authors,year,venue&limit=20` | ⚠️ Public key rate-limited to 429; get your own API key |

### Execution Priority

**Browser-first sources** (require interaction):
1. `browser.navigate` to conference search page
2. `browser.snapshot` to get result list
3. Extract title, abstract, authors, year, arXiv ID

**curl-able sources**:
- arXiv: `curl -s "https://arxiv.org/search/?searchtype=all&query=<Q>&max_results=20"` → grep/sed for titles
- DBLP: `curl -s "https://dblp.org/search?q=<Q>"` → extract `.title` / `.entry` blocks

**Fallback hierarchy** (when browser/curl both fail):
1. `web_search` + `site:scholar.google.com <QUERY> <VENUE>`
2. `web_search` + `site:scholar.baidu.com <QUERY>` (Chinese papers preferred)

### Venue Partition Reference
```
# CVF
CVPR 2026:  https://openaccess.thecvf.com/CVPR2026        → type in page search box
ICCV 2025:  https://openaccess.thecvf.com/ICCV2025
WACV 2026:  https://openaccess.thecvf.com/WACV2026

# OpenReview venue groups
ICLR 2026:   https://openreview.net/search?q=<Q>&group=ICLR.cc/2026/Conference
NeurIPS 2025: https://openreview.net/search?q=<Q>&group=NeurIPS.cc/2025/Conference

# PMLR
ICML:        https://proceedings.mlr.press/search/?q=<QUERY>
CoRL:         https://proceedings.mlr.press/CoRL/2025/search/?q=<QUERY>
COLT:         https://proceedings.mlr.press/COLT/2025/search/?q=<QUERY>

# ACL Anthology
Main:         https://aclanthology.org/search/?q=<QUERY>&start=0

# NeurIPS
Proceedings: https://proceedings.neurips.cc/paper_files/paper/<YEAR>/search
```

### Search Strategy

1. Extract primary keywords from the user's topic description
2. Expand with synonyms and related terms to build multiple query sets
3. Execute each query set across venues — collect papers per venue
4. **Browser interaction rules:**
   - After navigating, wait 2-3s for JS to render
   - Snapshot to confirm `<h2>` or paper list DOM exists before extracting
   - Max 2 tabs per venue search; close/reuse when done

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
