# paper-discovery 2.0 Patch

本 patch 描述 `paper-discovery` 技能在 Research OS 2.0 框架下需要额外执行的资产持久化动作。在完成 1.0 版本的所有原有职责后，必须额外执行以下步骤。

---

## 额外输出字段（在标准信封中新增）

```json
{
  "search_run_id": "search_<timestamp>_<queryhash8>",
  "artifacts_created": [
    {
      "type": "search_log",
      "artifact_id": "artifact_search_<uuid8>",
      "path": ".research-memory/searches/<search_run_id>.csv"
    }
  ],
  "cache_keys": [],
  "provenance": {
    "project_id": "proj_<slug>",
    "source_inputs": [],
    "llm_trace_ids": [],
    "event_ids": []
  }
}
```

---

## 步骤 1：生成 search_run_id

格式：`search_<YYYYMMDD>_<queryhash8>`
- `queryhash8` = MD5(query_text) 的前 8 位

---

## 步骤 2：搜索日志落盘（双写）

**项目层（镜像）：**
```
.research-os/<project>/searches/<search_run_id>.csv
.research-os/<project>/searches/<search_run_id>.json
```

**全局层：**
```
.research-memory/searches/<search_run_id>.csv
.research-memory/searches/<search_run_id>.json
```

### CSV 字段
```
paper_id,title,year,venue,authors,url,source,relevance_score,quality_score,is_duplicate,duplicate_of,included_in_triage
```

### JSON 字段（包含搜索上下文）
```json
{
  "search_run_id": "search_20260317_a3f2b1c0",
  "query_text": "...",
  "source": "Google Scholar | arXiv | Semantic Scholar | manual",
  "filters": {},
  "raw_count": 55,
  "after_dedup_count": 47,
  "after_rerank_count": 47,
  "reused_from_library_count": 16,
  "new_papers_count": 31,
  "timestamp": "<ISO 8601>",
  "schema_version": "2.0.0",
  "results": [...]
}
```

---

## 步骤 3：SQLite search_runs 表写入

调用编排器将以下信息写入 `research-memory.db` 的 `search_runs` 表：
- 所有字段按 SQLite schema 填写
- `csv_path` 和 `json_path` 指向全局层路径

---

## 步骤 4：全局论文注册

对每篇论文：

**A. 新论文（paper_id 在 SQLite `papers` 表中不存在）：**
- 插入 `papers` 表
- 创建 `.research-memory/papers/by-id/<paper_id>.json`（包含基本 metadata 和空的 history 数组）

**B. 已知论文（paper_id 已存在）：**
- 不修改 `papers` 主表
- 在 `paper_project_status` 表中为当前项目新增一行
- 在 `by-id/<paper_id>.json` 的 `project_refs` 数组中追加当前项目 ID（如未存在）

---

## 步骤 5：SQLite search_results 表写入

每篇论文写入 `search_results` 表，记录：
- 本次搜索的排序分数
- 是否为新发现
- 是否进入 triage

---

## 步骤 6：事件记录

追加事件到 `events.jsonl` 和 SQLite `events` 表：
```json
{
  "event_type": "search_completed",
  "entity_type": "search_run",
  "entity_id": "<search_run_id>",
  "payload": {
    "new_papers": 31,
    "reused_papers": 16,
    "total_candidates": 47
  }
}
```

对每篇新论文额外追加：
```json
{"event_type": "paper_discovered", "entity_type": "paper", "entity_id": "<paper_id>", ...}
```

---

## 步骤 7：显示统计（在 1.0 原有输出后追加）

```
[1.1 Discovery] 完成资产落盘
  搜索批次: <search_run_id>
  新论文注册: 31 篇  |  全局库命中: 16 篇（历史分析可复用）
  搜索日志: .research-memory/searches/<search_run_id>.csv
```
