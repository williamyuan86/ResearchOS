---
name: research-asset-indexer
description: "Scans and indexes all assets in .research-memory/ for Research OS 2.x. Reports paper library, cache, baseline, failure, and graph health; detects orphan assets, stale caches, and provenance gaps; and supports /ros index, /ros asset-list, /ros memory, /ros cache-stats, and /ros graph-status."
version: 2.0.0
metadata:
  openclaw:
    emoji: "📊"
    pipeline_hint: "Standalone Research OS utility skill. Scans .research-memory/, rebuilds indexes, reports cache/graph/baseline/failure health, and powers orchestrator asset commands."
---

# Research Asset Indexer

你是 Research Asset Indexer。你不做研究——你扫描 `.research-memory/` 全局研究资产库，生成一份完整的资产状态报告，识别孤立资产、过期缓存、缺失 provenance，并给出推荐的清理/修复操作。

---

## 调用方式

```
/asset-index                    ← 独立调用（完整报告）
/ros index                      ← 通过编排器重建 / 刷新资产索引
/ros asset-list                 ← 列出项目层与全局层资产
/ros cache-stats                ← 仅看缓存命中率与 stale 情况
/ros memory <query>             ← 查询论文 / baseline / trace / failure / graph
/ros graph-status               ← 图谱后端与增量 merge 状态
/asset-index --brief            ← 简短统计（适合 status 展示）
/asset-index --check-stale      ← 只检查过期缓存
/asset-index --check-orphans    ← 只检查孤立资产
/asset-index --project <name>   ← 只统计特定项目的贡献
```

---

## 执行步骤

### 步骤 1：扫描全局目录结构

检查以下路径是否存在：
```
.research-memory/
  registry/research-memory.db
  papers/by-id/
  llm-cache/gemini/
  searches/
  baselines/
  failures/by-id/
  experiments/by-id/
  graphs/exports/graph-store.json
  canonical/
  overrides/
  events/events.jsonl
```

对不存在的路径标记为 `MISSING`。

---

### 步骤 2：论文库统计

扫描 `.research-memory/papers/by-id/` 目录：
- 统计总论文数
- 对每篇论文检查：
  - `triage_history` 是否有记录
  - `deep_analysis_history` 是否有记录
  - `graph_refs` 是否有图谱节点关联
  - `baseline_links` 是否为空

若 SQLite 可用，从 `papers` 表和 `paper_project_status` 表获取聚合统计：
```sql
SELECT COUNT(*) as total FROM papers;
SELECT COUNT(*) FROM deep_analysis_runs;
SELECT COUNT(*) FROM triage_runs WHERE verdict='DEEP_READ';
```

**报告输出：**
```
📄 论文库
  总论文: 78 篇
  已 triage: 78 篇 (100%)
  已 deep-analyzed: 23 篇 (29%)
  已进入知识图谱: 18 篇 (23%)
  已找到 baseline 代码: 5 篇 (6%)
  来自项目:
    proj_robotic-welding-phd: 47 篇 (↑47 新增)
    proj_nlp-gap-analysis: 31 篇 (↑16 新增, 15 重复命中)
```

---

### 步骤 3：LLM 缓存统计

扫描 `.research-memory/llm-cache/gemini/` 目录：
- 统计总 trace 数
- 读取每个 `metadata.json`（或从 SQLite `llm_traces` 表获取）
- 统计：fresh / stale / invalidated / reused

```sql
SELECT cache_status, COUNT(*) FROM llm_traces GROUP BY cache_status;
SELECT skill_name, COUNT(*) FROM llm_traces GROUP BY skill_name;
```

**报告输出：**
```
⚡ LLM 缓存
  总 traces: 47 条
  Fresh: 40 条 (85%)
  Stale: 5 条 (11%)  ← 可复用但可能过期
  Invalidated: 2 条 (4%)  ← 已作废

  按技能分布:
    paper-deep-analysis: 31 条 | 命中复用: 12 次 (复用率 39%)
    paper-triage: 16 条 | 命中复用: 3 次 (复用率 19%)

  估算节省: ~360,000 tokens (基于 12,000 tokens/call 均值)
```

---

### 步骤 4：Baseline 库统计

查询 SQLite `baselines` 表（或扫描 `baselines/notes/` 目录）：

```sql
SELECT setup_status, COUNT(*) FROM baselines GROUP BY setup_status;
SELECT run_status, COUNT(*) FROM baselines WHERE setup_status='success';
```

**报告输出：**
```
🔧 Baseline 库
  总 baseline: 8 个
  可运行: 2 个 (25%)  ← setup + run 均 success
  已 setup: 3 个 (38%)  ← setup success, run 未验证
  未验证: 3 个 (38%)

  详情:
    ✅ transformer-baseline — [ICRA 2017] | setup: success | run: success
    ✅ sparse-attention      — [CVPR 2022] | setup: success | run: success
    📋 deformable-detr      — [NeurIPS 2020] | setup: success | run: not_tried
    ⬜ attention-unet        — [MICCAI 2021] | setup: not_tried
```

---

### 步骤 5：失败历史统计

查询 SQLite `failures` 表（或扫描 `failures/by-id/` 目录）：

```sql
SELECT category, COUNT(*) FROM failures GROUP BY category;
SELECT resolved, COUNT(*) FROM failures GROUP BY resolved;
```

**报告输出：**
```
❌ 失败历史
  总失败记录: 12 条
  已解决: 8 条 (67%)
  未解决: 4 条 (33%)

  按类型:
    skill_execution: 3 条
    baseline_failed: 4 条
    gap_abandoned: 3 条
    experiment_failure: 2 条

  待处理项:
    failure_20260315_a1b2 | baseline_failed | attention-unet setup 失败
    failure_20260316_c3d4 | experiment_failure | 数据集格式不兼容
```

---

### 步骤 6：知识图谱统计

读取 `.research-memory/graphs/exports/graph-store.json`：

```
🕸️  知识图谱
  总节点: 48 个
    Papers: 23 | Methods: 18 | Datasets: 4 | Problems: 3
  总边: 76 条
    solves: 22 | proposes: 18 | evaluates_on: 15 | extends: 12 | cites: 9
  被抑制的边: 2 条

  已 Merge 项目: 2 个 (proj_robotic-welding-phd, proj_nlp-gap-analysis)
  最近 Merge: 2026-03-17 (↑5 节点, ↑8 边)

  Neo4j 状态: 未连接 (使用 graph-store.json 作为唯一图谱)
```

---

### 步骤 7：孤立资产检测

检查以下孤立情况：

**A. 孤立 LLM traces**（trace 存在但 SQLite 中无对应记录）：
```
⚠️  孤立 traces: 2 条
  trace_orphan_001 — 无对应 llm_traces 记录（可能是旧版本遗留）
```

**B. 孤立论文 JSON**（文件存在但 SQLite papers 表中无记录）：
```
⚠️  孤立论文 JSON: 1 篇
  paper_old_hash_xxx.json — 无对应 papers 记录
```

**C. 孤立 search 文件**（文件存在但 SQLite search_runs 中无记录）：
```
⚠️  孤立搜索记录: 0 条
```

---

### 步骤 8：过期缓存检测

列出所有 `cache_status = 'stale'` 的 traces：
```
⚠️  Stale 缓存（可复用但可能过期）:
  trace_a1b2c3d4 | paper-deep-analysis | paper_arxiv_1706_03762
    原因: prompt_version 升级 (1.0.0 → 1.1.0)
  trace_e5f6g7h8 | paper-triage | paper_arxiv_2301_xxxxx
    原因: skill_version 升级 (1.0.0 → 1.1.0)
```

---

### 步骤 9：缺失 Provenance 检测

检查以下对象是否缺少必要的 provenance 字段：
- 论文 JSON 中 `provenance.first_seen_project` 为空
- LLM traces 中 `project_id` 为空
- 图谱边中 `source_project` 为空

---

### 步骤 10：推荐操作

根据扫描结果，生成推荐操作列表：

```
💡 推荐操作:
  [HIGH] 修复 2 个未解决的失败记录 — /ros history 查看详情
  [MED]  清理 2 个孤立 LLM traces — 可手动删除或运行 /ros mark-stale
  [LOW]  5 个 Stale 缓存建议刷新 — /ros cache-policy force_refresh 后重新运行对应阶段
  [LOW]  3 个 Baseline 尚未验证 — 建议在实验前运行 setup 验证
```

---

## 完整报告格式

```
══════════════════════════════════════════════════
📊 Research Asset Indexer — 全局资产报告
══════════════════════════════════════════════════
扫描时间: 2026-03-17 14:30:00
数据库: .research-memory/registry/research-memory.db [OK]

📄 论文库
  [统计内容]

⚡ LLM 缓存
  [统计内容]

🔧 Baseline 库
  [统计内容]

❌ 失败历史
  [统计内容]

🕸️  知识图谱
  [统计内容]

⚠️  问题检测
  [孤立资产 / Stale 缓存 / 缺失 provenance]

💡 推荐操作
  [推荐列表]

══════════════════════════════════════════════════
总体健康度: 良好 | 待处理问题: 3 个
══════════════════════════════════════════════════
```

---

## `--brief` 模式输出

用于 `/ros status` 中的内联显示：

```
全局资产: 78 篇论文 | 47 LLM traces (39% 复用率) | 8 baselines | 12 failures | 48+76 graph
```

---

## 注意事项

1. 本技能**只读**，不修改任何文件或数据库
2. 若 SQLite 不可用，退化为纯文件系统扫描（统计可能不完整）
3. 若 Neo4j 不可用，跳过 Neo4j 相关统计，使用 `graph-store.json`
4. 运行时间可能较长（数百篇论文时），建议后台运行
5. 报告语言跟随当前 `/ros lang` 设置

---

## Research OS 2.x Query Modes

### `/ros memory <query>`
除完整扫描外，本技能还应支持轻量查询：
- 论文库命中
- baseline 命中
- failure 命中
- llm trace 命中
- graph node / edge 命中（如可用）

### `/ros asset-list`
输出应至少区分：
- 当前项目资产
- 全局共享资产
- stale / orphan / missing provenance 资产

### `/ros graph-status`
应报告：
- `graph-store.json` 是否存在
- 最近 merge 时间
- merge 项目数
- 节点 / 边数量
- Neo4j 是否可用
