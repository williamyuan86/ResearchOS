# paper-deep-analysis 2.0 Patch

本 patch 描述 `paper-deep-analysis` 技能在 Research OS 2.0 框架下需要额外执行的资产持久化动作。在完成 1.0 版本的所有原有职责（7D 分析输出）后，必须额外执行以下步骤。

---

## 额外输出字段

```json
{
  "artifacts_created": [
    {
      "type": "llm_trace",
      "artifact_id": "artifact_llm_trace_<uuid8>",
      "paper_id": "<paper_id>",
      "path": ".research-memory/llm-cache/gemini/<trace_id>/"
    },
    {
      "type": "paper_analysis",
      "artifact_id": "analysis_<paper_id>_<timestamp8>",
      "paper_id": "<paper_id>",
      "path": ".research-memory/papers/by-id/<paper_id>.json"
    }
  ],
  "cache_keys": [
    "gemini:paper-deep-analysis:<paper_id>:<skill_version>:<prompt_version>:<prompt_hash>"
  ],
  "provenance": {
    "project_id": "proj_<slug>",
    "source_inputs": ["<paper_id>"],
    "llm_trace_ids": ["trace_<uuid8>"],
    "event_ids": []
  }
}
```

---

## 步骤 0：缓存检查（在调用 LLM 之前）

在发起实际 LLM 调用前，编排器先执行缓存检查：

1. 计算 `input_hash` = SHA256(normalized_paper_content)
2. 计算 `prompt_hash` = SHA256(prompt_text)
3. 在 SQLite `llm_traces` 中查询：
   ```sql
   SELECT * FROM llm_traces
   WHERE skill_name = 'paper-deep-analysis'
   AND paper_id = ?
   AND cache_status != 'invalidated'
   ORDER BY timestamp DESC LIMIT 1
   ```
4. 如果命中且 `cache_policy != 'force_refresh'`：
   - 读取 `response.json` 作为本次分析结果
   - 跳过实际 LLM 调用
   - 将 `cached_from_previous: true` 写入输出信封
   - `artifact_refs.cache_hits += 1`
   - 显示：`[⚡ 缓存命中] paper_arxiv_xxx — 跳过 Gemini 调用（来自项目 <source_project>）`
5. 未命中则继续步骤 1

---

## 步骤 1：生成 trace_id 和 analysis_id

- `trace_id` = `trace_<uuid8>`（每次 LLM 调用唯一）
- `analysis_id` = `analysis_<paper_id>_<YYYYMMDD>`

---

## 步骤 2：LLM Trace 完整保存

每次 Gemini（或其他 LLM）调用后，保存完整 trace：

```
.research-memory/llm-cache/gemini/<trace_id>/
  request.json      ← 发送的结构化请求（含 paper metadata、system instruction）
  prompt.txt        ← 发送的完整 prompt 文本（human-readable）
  response.txt      ← 原始返回文本（未解析，保留格式）
  response.json     ← 解析后的 7D 分析结构
  metadata.json     ← 调用元信息（见下）
  page-text.txt     ← 可选：来自 AI Studio 页面的抓取原文
```

### metadata.json

```json
{
  "llm_trace_id": "trace_<uuid8>",
  "project_id": "proj_<slug>",
  "paper_id": "paper_<id>",
  "phase": "1.3",
  "skill_name": "paper-deep-analysis",
  "skill_version": "1.0.0",
  "prompt_version": "1.0.0",
  "schema_version": "2.0.0",
  "model_name": "gemini-2.0-pro",
  "input_hash": "sha256_of_normalized_input",
  "prompt_hash": "sha256_of_prompt_text",
  "source_hash": "sha256_of_paper_source",
  "cache_key": "gemini:paper-deep-analysis:<paper_id>:1.0.0:1.0.0:<prompt_hash8>",
  "cache_status": "fresh",
  "stale_reason": null,
  "superseded_by": null,
  "cached_from_previous": false,
  "timestamp": "<ISO 8601>",
  "latency_ms": 12300,
  "status": "success | failed | timeout",
  "source_url": "https://aistudio.google.com/app/prompts/..."
}
```

---

## 步骤 3：SQLite llm_traces 表写入

将 metadata 写入 `llm_traces` 表。

---

## 步骤 4：SQLite deep_analysis_runs 表写入

```
analysis_id, project_id, paper_id, timestamp, llm_trace_id,
summary, innovation_type, baseline_credibility, paradigm_type,
long_term_value, must_read_competitors_json,
output_path, schema_version, skill_version, prompt_version
```

提取 7D 分析中的关键结论字段填入：
- `innovation_type`: architecture | method | dataset | framework | application | theoretical
- `baseline_credibility`: high | medium | low | unknown
- `paradigm_type`: supervised | unsupervised | RL | hybrid | ...
- `long_term_value`: high | medium | low

---

## 步骤 5：更新论文详情 JSON

在 `.research-memory/papers/by-id/<paper_id>.json` 的 `deep_analysis_history` 数组中追加：

```json
{
  "analysis_id": "analysis_<paper_id>_<timestamp8>",
  "timestamp": "<ISO 8601>",
  "project_id": "proj_<slug>",
  "llm_trace_id": "trace_<uuid8>",
  "model": "gemini-2.0-pro",
  "skill_version": "1.0.0",
  "prompt_version": "1.0.0",
  "innovation_type": "architecture",
  "long_term_value": "high",
  "analysis_summary": "7D 分析摘要（200字以内）"
}
```

---

## 步骤 6：更新 paper_project_status 表

```
deep_analysis_done = 1
cached_ai_analysis = 1
```

---

## 步骤 7：调试模式额外保存

当 `debug_mode: true` 时，额外保存到项目层：
```
.research-os/<project>/traces/1.3-<paper_id>-prompt.txt
.research-os/<project>/traces/1.3-<paper_id>-response.txt
```

---

## 步骤 8：事件记录

```json
{
  "event_type": "deep_analysis_completed",
  "entity_type": "paper",
  "entity_id": "<paper_id>",
  "payload": {
    "analysis_id": "analysis_xxx",
    "llm_trace_id": "trace_xxx",
    "cached": false,
    "innovation_type": "architecture"
  }
}
```

---

## 步骤 9：显示统计

```
[1.3 Deep Analysis] 完成资产落盘
  paper_arxiv_1706_03762: ✅ 已分析 | LLM trace: trace_a1b2c3d4
  paper_arxiv_2301_xxxxx: ⚡ 缓存命中（来自项目 nlp-gap-analysis，跳过调用）
  新增 traces: 4 | 缓存命中: 2 | 命中率: 33%
```

---

## 失败处理

若 LLM 调用失败：
1. 写入 `metadata.json` 中 `status: "failed"`
2. 仍然写入 `llm_traces` 表（记录失败）
3. 追加一条失败记录到 SQLite `failures` 表
4. 创建 `failures/by-id/<failure_id>.json`
5. **不重试**，报告给编排器处理
