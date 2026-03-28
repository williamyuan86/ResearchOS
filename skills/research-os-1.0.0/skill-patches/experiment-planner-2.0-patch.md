# experiment-planner 2.0 Patch

本 patch 描述 `experiment-planner` 技能在 Research OS 2.0 框架下需要额外执行的资产持久化动作。在完成 1.0 版本的所有原有职责（实验方案设计输出）后，必须额外执行以下步骤。

---

## 核心新增能力：从"建议 baseline"升级为"查询已有 baseline 资产"

**1.0 行为**：
- 基于知识图谱和 gap 分析，推荐 baseline 列表
- 输出实验方案

**2.0 新增行为**：
- 在推荐 baseline 前，先查询全局 `.research-memory/baselines/` 和 SQLite `baselines` 表
- 标记哪些 baseline 已经在本地注册、已经可运行
- 将新 baseline 注册到全局库
- 创建 experiment_run 记录

---

## 步骤 0：查询已有 Baseline（在生成方案前）

在开始实验方案设计之前，查询 SQLite `baselines` 表：
```sql
SELECT * FROM baselines
WHERE datasets_supported_json LIKE '%<dataset_name>%'
   OR metrics_supported_json LIKE '%<metric_name>%'
```

在展示 baseline 推荐时，标注状态：
```
推荐 Baseline:
  ✅ transformer-baseline (baseline_tf_t2t_xxx) — 已注册，可运行 [setup: success, run: success]
  📋 deformable-detr (baseline_ddetr_yyy)     — 已注册，未验证 [setup: not_tried]
  🆕 attention-unet (paper_arxiv_2209_zzz)    — 未注册，需要查找
```

---

## 步骤 1：额外输出字段

```json
{
  "baseline_query_results": {
    "known_baselines": [
      {
        "baseline_id": "baseline_tf_t2t_xxx",
        "name": "transformer-baseline",
        "setup_status": "success",
        "run_status": "success",
        "is_new": false
      }
    ],
    "new_baselines": [
      {
        "name": "attention-unet",
        "paper_id": "paper_arxiv_2209_zzz",
        "repo_url": "https://github.com/...",
        "is_new": true
      }
    ]
  },
  "artifacts_created": [
    {
      "type": "baseline_entry",
      "artifact_id": "baseline_<id>",
      "path": "SQLite baselines table"
    },
    {
      "type": "experiment_run",
      "artifact_id": "exp_<project_slug>_<timestamp8>",
      "path": "SQLite experiment_runs table"
    }
  ],
  "provenance": {
    "project_id": "proj_<slug>",
    "source_inputs": ["gap_output_id", "kg_output_id"],
    "llm_trace_ids": [],
    "event_ids": []
  }
}
```

---

## 步骤 2：新 Baseline 注册

对每个实验方案中列出的新 baseline（在全局库中不存在）：

**A. 写入 SQLite `baselines` 表：**
```
baseline_id = baseline_<repohash8|namehash8>
name = "attention-unet"
paper_id = "paper_arxiv_2209_zzz"
repo_url = "https://github.com/..."
framework = "PyTorch"
language = "Python"
official_status = "unknown"
repo_health = "unknown"
setup_status = "not_tried"
run_status = "not_tried"
datasets_supported_json = '["COCO", "ImageNet"]'
metrics_supported_json = '["mAP", "IoU"]'
last_checked = "<today>"
```

**B. 创建 notes 文件：**
```
.research-memory/baselines/notes/<baseline_id>.md
```
初始内容：
```markdown
# <baseline_name>

**Paper:** <paper_title> (<paper_id>)
**Repo:** <repo_url>
**Framework:** <framework>
**Datasets:** <datasets>
**Metrics:** <metrics>

## Setup Notes
(未验证)

## Run Notes
(未验证)

## Reproducibility Notes
<来自 experiment-planner 的初步评估>
```

---

## 步骤 3：创建 Experiment Run 记录

在 SQLite `experiment_runs` 表中为本次实验方案创建记录：

```json
{
  "experiment_id": "exp_<project_slug>_<timestamp8>",
  "project_id": "proj_<slug>",
  "related_paper_ids_json": "[\"paper_arxiv_xxx\", ...]",
  "related_baseline_ids_json": "[\"baseline_xxx\", ...]",
  "dataset_ids_json": "[\"COCO\", \"ImageNet\"]",
  "config_path": ".research-os/<project>/outputs/4-experiment-plan.json",
  "status": "planned",
  "started_at": null,
  "ended_at": null
}
```

---

## 步骤 4：人类检查点展示增强

在 CP2 的展示中，额外显示 Baseline 资产状态：

```
★ HUMAN CHECKPOINT 2: 审批实验方案
═══════════════════════════════════════════════

[原有内容：完整实验方案]

Baseline 资产状态:
  ✅ transformer-baseline — 已注册可运行（来自 nlp-gap-analysis 项目）
  📋 deformable-detr      — 已注册未验证（需要 setup）
  🆕 attention-unet       — 已注册到全局库（setup_status: not_tried）

全局库命中节省了重新寻找 baseline 的工作量: 1/3 个已可直接使用
```

---

## 步骤 5：事件记录

```json
{"event_type": "baseline_registered", "entity_type": "baseline", "entity_id": "baseline_xxx", ...}
{"event_type": "experiment_planned", "entity_type": "experiment", "entity_id": "exp_xxx", ...}
```

---

## 步骤 6：Experiment Exec 完成后（阶段 4.2 结束时）

当 Stage 4.2 EXPERIMENT_EXEC 完成（或失败）时，编排器更新 experiment_runs 记录：

**成功时：**
```sql
UPDATE experiment_runs SET status='completed', result_summary='...', ended_at='...' WHERE experiment_id='...'
```

**失败时：**
```sql
UPDATE experiment_runs SET status='failed', failure_type='...', ended_at='...' WHERE experiment_id='...'
```
同时写入 `failures` 表。

---

## 步骤 7：显示统计

```
[4.1 Experiment Plan] 完成资产落盘
  新注册 Baseline: 1 个 (attention-unet)
  已知 Baseline 命中: 2 个 (可直接使用 1 个)
  实验运行记录已创建: exp_robotic_20260317_a1b2c3d4
```
