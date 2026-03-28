# knowledge-graph-builder 2.0 Patch

本 patch 描述 `knowledge-graph-builder` 技能在 Research OS 2.0 框架下需要额外执行的资产持久化动作。核心变化：从"一次性输出图谱 JSON"升级为"增量 Merge 到全局持久图谱"。

---

## 核心理念变化

**1.0 行为**：
- 构建当前批次论文的知识图谱
- 输出到 `outputs/2.1-knowledge-graph.json`
- 传给下游技能

**2.0 新增行为**：
- 额外将本次图谱增量 Merge 到全局 `.research-memory/graphs/exports/graph-store.json`
- 写入 SQLite `graph_nodes_index` 和 `graph_edges_index` 表
- 可选：Ingest 到 Neo4j
- 记录 Merge 日志

> **保留 1.0 行为**：`outputs/2.1-knowledge-graph.json` 和 `summaries/2.1-knowledge-graph.md` 继续生成，供下游技能读取。

---

## 额外输出字段

```json
{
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

---

## 步骤 1：读取全局图谱

读取 `.research-memory/graphs/exports/graph-store.json`（如不存在则使用空图谱模板）。

---

## 步骤 2：规范化与 Canonical 查询

在 Merge 每个节点前，先查询 Canonical Registry：

**A. 方法节点：** 查询 `.research-memory/canonical/methods.json` 和 SQLite `canonical_aliases`
- 若有别名映射，使用 canonical_name 作为 merge key

**B. 数据集节点：** 查询 `.research-memory/canonical/datasets.json`

**C. 会议/期刊节点：** 查询 `.research-memory/canonical/venues.json`

若 canonical registry 中没有映射，使用原始名称，并将规范化过程记录到 `normalization_version`。

---

## 步骤 3：节点 Merge

**Merge Key 优先级：**

| 节点类型 | Merge Key（优先级从高到低） |
|---------|--------------------------|
| Paper | `doi` → `arxiv_id` → `normalized_title_hash` |
| Method | `canonical_name + family` |
| Dataset | `canonical_dataset_name` |
| Problem | `normalized_problem_phrase` |
| Metric | `canonical_metric_name` |

**Merge 规则：**

- **节点不存在**：写入新节点，设置 `first_seen = <timestamp>`, `source_count = 1`
- **节点已存在**：
  - `last_updated = <timestamp>`
  - `source_count += 1`
  - 保留原有 `first_seen`
  - 合并 `source_papers` 数组（去重追加）
  - 不覆盖已有的 `node_id`

生成 `node_id`：`node_<entity_type>_<canonical_hash8>`

---

## 步骤 4：边 Merge

**Merge Key：** `node_id_src + relation + node_id_tgt`（组合哈希）

**边结构（每条边必须携带完整 provenance）：**

```json
{
  "edge_id": "edge_<src8>_<rel>_<tgt8>_<hash4>",
  "source_node_id": "node_method_xxx",
  "target_node_id": "node_problem_yyy",
  "relation": "solves",
  "confidence": "strong | moderate | weak | inferred",
  "evidence_type": "explicit | implied | inferred",
  "evidence_papers": ["paper_arxiv_1706_03762"],
  "llm_trace_ids": ["trace_a1b2c3d4"],
  "first_seen": "<date>",
  "last_updated": "<date>",
  "source_count": 1,
  "source_project": "proj_<slug>",
  "is_manual_override": false,
  "is_suppressed": false
}
```

**Merge 规则：**
- **边不存在**：写入新边
- **边已存在**（相同 merge key）：
  - `last_updated = <timestamp>`
  - `source_count += 1`
  - `evidence_papers` 追加（去重）
  - `llm_trace_ids` 追加（去重）
  - 保留 `first_seen`

**抑制检查**：写入前查询 `overrides/suppressed-edges.json`，若该边在列表中，设置 `is_suppressed: true`，不写入 Neo4j（但写入 SQLite 索引，保留记录）。

---

## 步骤 5：更新全局图谱快照

将 Merge 后的完整图谱写入：
```
.research-memory/graphs/exports/graph-store.json
```

格式：
```json
{
  "schema_version": "2.0.0",
  "last_updated": "<ISO 8601>",
  "merge_count": <N>,
  "projects_merged": ["proj_1", "proj_2"],
  "nodes": {
    "papers": [...],
    "methods": [...],
    "datasets": [...],
    "problems": [...],
    "metrics": [...]
  },
  "edges": [...]
}
```

---

## 步骤 6：追加 Merge 日志

追加到 `.research-memory/graphs/update-log.jsonl`（append-only）：
```json
{"timestamp":"<ISO 8601>","project_id":"proj_<slug>","nodes_added":5,"nodes_merged":3,"edges_added":8,"edges_merged":2,"edges_suppressed":0,"merge_version":"2.0.0","normalization_version":"1.0.0"}
```

---

## 步骤 7：SQLite graph_nodes_index / graph_edges_index 更新

将所有节点和边的元数据写入对应 SQLite 表（用于快速查询，不重复存储全量数据）。

---

## 步骤 8：Neo4j Ingest（可选，如 Neo4j 可用）

若配置了 Neo4j 连接：
- 使用 `MERGE` 语义写入所有节点
- 使用 `MERGE` 语义写入所有边（基于 `edge_id`）
- 更新边的 provenance 属性
- 被抑制的边（`is_suppressed: true`）跳过

Neo4j 不可用时：静默跳过此步骤，graph-store.json 作为唯一持久图谱。

---

## 步骤 9：事件记录

```json
{
  "event_type": "graph_merged",
  "entity_type": "graph",
  "entity_id": "global_graph",
  "payload": {
    "project_id": "proj_<slug>",
    "nodes_added": 5,
    "nodes_merged": 3,
    "edges_added": 8,
    "edges_merged": 2,
    "merge_count": 4
  }
}
```

---

## 步骤 10：显示统计

```
[2.1 Knowledge Graph] 完成全局图谱增量 Merge
  本次新增节点: 5  |  Merge 节点: 3  |  总节点: 48
  本次新增边: 8    |  Merge 边: 2    |  总边: 76
  全局图谱累计: 3 个项目已合并
  图谱快照: .research-memory/graphs/exports/graph-store.json
```

---

## 步骤 11：导出 Research OS UI 格式（强制）

完成全局图谱 Merge 后，**必须**调用转换脚本将图谱导出为 UI 可直接消费的格式。

**执行命令（由 orchestrator 调用，非 LLM 生成）：**

```bash
python3 <research-os-ui-root>/tools/kg-to-ui.py \
  --input   .research-memory/graphs/exports/graph-store.json \
  --project-id   <project_slug> \
  --project-name "<project_display_name>" \
  --project-title "<graph_title>" \
  --output-dir   <research-os-ui-root>/data/ \
  --update-projects <research-os-ui-root>/projects.json \
  --validate
```

**这一步是硬性要求，不是可选的：**
- 如果脚本返回非零退出码（验证失败），本阶段标记为 `partial`，不允许推进到 2.2
- 如果脚本不存在，报错并记录 `failure`，提示用户检查 UI 工具路径
- 脚本的 stdout 写入 `.research-os/<project>/logs/2.1-ui-export.log`

**输出产物：**

```json
{
  "type": "ui_graph_export",
  "artifact_id": "artifact_ui_graph_<uuid8>",
  "path": "<research-os-ui-root>/data/<project_slug>.json"
},
{
  "type": "projects_registry_update",
  "artifact_id": "artifact_projects_<uuid8>",
  "path": "<research-os-ui-root>/projects.json"
}
```

**验证内容（kg-to-ui.py --validate 自动运行）：**
- 节点 ID 唯一
- 所有边的 source/target 存在于 nodes
- type 字段在枚举范围内（paper/method/problem/dataset/metric）
- code 字段如非 null 则必须以 `https://` 开头
- 孤立节点输出 warning

**进度输出：**

```
[2.1 UI Export] 导出 Research OS UI 格式
  节点: <N>  |  边: <E>
  输出: <research-os-ui-root>/data/<project_slug>.json
  projects.json: 已更新
  验证: ✓ 通过 / ✗ 失败（见日志）
```

---

## 注意事项

1. **Merge 是幂等的**：同一批论文重复运行此步骤，结果应相同（`source_count` 不增加）
2. **不要覆盖 `first_seen`**：这是节点/边被发现时间的永久记录
3. **不要删除旧节点**：即使某篇论文在当前项目中被 triage 为 REJECT，其图谱节点仍保留（可能被其他项目复用）
4. **`is_suppressed` 不等于删除**：被抑制的边保留在 SQLite 索引中，但不出现在 Neo4j 和可视化中
5. **步骤 11 是强制的**：UI 格式导出失败会阻断阶段推进，确保可视化与图谱同步
