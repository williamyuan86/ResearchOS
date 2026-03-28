# paper-triage 2.0 Patch

本 patch 描述 `paper-triage` 技能在 Research OS 2.0 框架下需要额外执行的资产持久化动作。在完成 1.0 版本的所有原有职责（verdict 输出、DEEP_READ 筛选）后，必须额外执行以下步骤。

---

## 额外输出字段

```json
{
  "artifacts_created": [
    {
      "type": "triage_verdict",
      "artifact_id": "triage_<paper_id>_<timestamp8>",
      "paper_id": "<paper_id>",
      "path": ".research-memory/papers/by-id/<paper_id>.json"
    }
  ],
  "artifacts_updated": [
    {
      "type": "paper_project_status",
      "path": "SQLite paper_project_status table"
    }
  ],
  "provenance": {
    "project_id": "proj_<slug>",
    "llm_trace_ids": ["trace_<uuid8>"],
    "event_ids": []
  }
}
```

---

## 步骤 1：为每篇论文生成 triage_id

格式：`triage_<paper_id>_<YYYYMMDD>`
- 同一论文同一天可能被 triage 多次，此时在末尾加序号：`triage_<paper_id>_<YYYYMMDD>_2`

---

## 步骤 2：SQLite triage_runs 表写入

对每篇论文写入 `triage_runs` 表：
```
triage_id, project_id, paper_id, timestamp, verdict, triage_score,
reasons_json, output_path, llm_trace_id, schema_version, skill_version, prompt_version
```

> **注意：REJECT 和 SKIM_ONLY 的论文同样必须写入，不能只写 DEEP_READ。**
> REJECT 论文的历史是最有价值的资产之一——它记录了为什么放弃，防止未来重复评估同一死路。

---

## 步骤 3：更新论文详情 JSON

在 `.research-memory/papers/by-id/<paper_id>.json` 的 `triage_history` 数组中**追加**（不覆盖）：

```json
{
  "triage_id": "triage_<paper_id>_<timestamp8>",
  "timestamp": "<ISO 8601>",
  "project_id": "proj_<slug>",
  "verdict": "REJECT | SKIM_ONLY | DEEP_READ",
  "reasons": ["理由1", "理由2"],
  "triage_score": 8.5,
  "llm_trace_id": "trace_<uuid8>",
  "skill_version": "1.0.0",
  "prompt_version": "1.0.0"
}
```

如果论文 JSON 文件不存在（理论上应由 paper-discovery 创建），则创建。

---

## 步骤 4：更新 paper_project_status 表

更新当前项目下每篇论文的 `triage_status` 列为对应 verdict。

---

## 步骤 5：保存完整 triage 输出（含所有论文，不只 DEEP_READ）

```
.research-os/<project>/outputs/1.2-triage-full.json
```

格式：
```json
{
  "project_id": "proj_<slug>",
  "timestamp": "<ISO 8601>",
  "total_papers": 47,
  "deep_read_count": 6,
  "skim_only_count": 12,
  "reject_count": 29,
  "verdicts": [
    {
      "paper_id": "paper_arxiv_xxx",
      "title": "...",
      "verdict": "REJECT",
      "reasons": ["..."],
      "triage_score": 3.2
    }
  ],
  "schema_version": "2.0.0"
}
```

> 注意：1.0 版本的 `1.2-triage.json` 只含 DEEP_READ 列表（用于传给下游技能），2.0 额外新建 `1.2-triage-full.json` 含所有论文，两个文件都保留。

---

## 步骤 6：事件记录

对每篇论文追加事件：
```json
{
  "event_type": "paper_triage_completed",
  "entity_type": "paper",
  "entity_id": "<paper_id>",
  "payload": {
    "verdict": "REJECT | SKIM_ONLY | DEEP_READ",
    "triage_score": 3.2,
    "triage_id": "triage_xxx"
  }
}
```

---

## 步骤 7：LLM Trace 保存（如 triage 使用了 LLM）

若 triage 过程中调用了 Gemini 或其他 LLM：
- 保存 trace 到 `.research-memory/llm-cache/gemini/<trace_id>/`
- 写入 SQLite `llm_traces` 表
- 在 triage_runs 的 `llm_trace_id` 字段记录

---

## 步骤 8：显示统计

```
[1.2 Triage] 完成资产落盘
  DEEP_READ: 6 篇  |  SKIM_ONLY: 12 篇  |  REJECT: 29 篇
  完整 triage 记录（含 REJECT 理由）: outputs/1.2-triage-full.json
  所有 verdict 已写入全局论文库
```
