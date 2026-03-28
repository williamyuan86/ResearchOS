---
name: paper-triage
description: "20-minute paper triage with Gemini/AI Studio plus Research OS 2.0 asset persistence and verification hooks. Forces a REJECT / SKIM_ONLY / DEEP_READ decision, preserves triage history for every paper, writes verdicts back to global research memory, and emits batch/item manifests so Research OS can verify true completion instead of trusting self-reported success. Bilingual (Chinese/English)."
version: 2.7.0
metadata:
  openclaw:
    emoji: "🧪"
    pipeline_hint: "Part of Research OS Stage 1. Performs kill-or-read triage, preserves REJECT reasons, and writes verdict history back to global research memory."
---

# 论文快速分诊 (Gemini 增强版)

> 核心法则：真正值得精读的论文，在 10-15 分钟内就会让你产生"我有想法了"的冲动。如果没有这个冲动，果断放弃。

## 执行策略 (一级降级)

本技能采用一级降级策略，优先使用 AI Studio：

1. **主路径**: 浏览器 → Google AI Studio → Gemini
   - URL: `https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-pro-preview&pli=1`
   - 超时设置: 180 秒/次
   - 重试次数: **5 次**（增加尝试次数）
   - 每次重试间隔: 10 秒

2. **兜底路径**: 本地 LLM 直接分析
   - 当 AI Studio 5 次尝试均失败时触发
   - 使用当前会话模型完成 triage
   - 记录 `source: local_llm`

**重要**: 不再使用 Gemini runner（不稳定）

---

## ⚠️ 重要技巧：使用历史会话

**核心原则**: 不要每次都新建 session！Google 会识别出你是机器人。

**正确做法**:
1. **优先使用已有 AI Studio 标签页**
   - 使用 `browser(action=tabs)` 检查是否已有 AI Studio 会话
   - 如果有，focus 到已有会话继续聊天
   
2. **刷新页面而非新建**
   - 如果遇到 permission denied 错误
   - 刷新页面 (重新打开 URL) 而非新建
   - 刷新后 API key 通常会自动保持

3. **人类行为模拟**
   - 不要每次都创建新 session
   - 在历史会话中继续对话
   - 人类不会每次都打开新标签页

---

## 执行流程

### 步骤 1: 准备 Prompt

整理论文信息（标题、摘要、链接等），与 Fixed Prompt Template 拼接。

### Prompt 完整性硬规则

发送到 AI Studio 的实际 prompt，必须包含 **完整的 Fixed Prompt Template 主体** 加上论文材料。

禁止做法：
- 把固定 prompt 压缩成“帮我快速分诊这篇论文”之类的摘要版
- 只保留阶段标题或输出格式，删除评分卡与裁决规则
- 把原 prompt 改写成几条短 bullet 后直接提交
- 只保留“REJECT / SKIM_ONLY / DEEP_READ 三选一”的一句话说明

提交前必须检查实际要发出的 prompt 中至少包含以下锚点：
- `# 论文快速分诊`
- `## 阶段 1：生死三分钟（0-3 min）`
- `## 阶段 5：强制裁决（18-20 min）`
- `### 快速记分卡`
- `## 分诊结论`
- `## 方法快照`

如果以上任一锚点缺失：
- 视为 prompt 被错误摘要化
- 不允许提交到 AI Studio
- 必须重新拼接完整 prompt

如果浏览器自动填入过程中无法可靠保留完整 prompt：
- 不要私自压缩 prompt
- 应输出或落盘完整 prompt，供人工粘贴

### 步骤 2: 尝试浏览器路径 (最多 5 次)

```
浏览器操作:
1. open: https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-pro-preview&pli=1
2. 等待页面加载 (timeout: 30s)
3. 定位输入框，填入完整 prompt
4. 提交前检查 prompt 是否仍保留完整锚点
5. 提交，等待响应 (timeout: 180s)
6. 捕获输出

重试逻辑:
- 第1次失败 → 等待10秒 → 重试
- 第2次失败 → 等待10秒 → 重试
- 第3次失败 → 等待10秒 → 重试
- 第4次失败 → 等待10秒 → 重试
- 第5次失败 → 降级到 local_llm
```

- 若成功 → 记录 `source: ai_studio`，进入结果解析
- 若 5 次均失败 → 进入步骤 3

### 步骤 3: 本地 LLM 兜底

```
本地分析:
- 使用当前会话模型
- 应用相同的五阶段 triage 框架
- 强制给出 REJECT/SKIM_ONLY/DEEP_READ 裁决
```

- 记录 `source: local_llm`

---

## Fixed Prompt Template

当向 Gemini/LLM 发送请求时，必须保留以下核心分诊框架，并在裁决后追加“方法快照”抽取。

```text
# 论文快速分诊 

核心法则：真正值得精读的论文，在 10-15 分钟内就会让你产生"我有想法了"的冲动。如果没有这个冲动，果断放弃。

你的任务是在严格的 20 分钟时间框架内，完成五个阶段的快速判断，最终给出 **REJECT / SKIM_ONLY / DEEP_READ** 三选一裁决。

---

## 阶段 1：生死三分钟（0-3 min）

只看两样东西：摘要 + 第一张图/表。

检查清单：
- 研究问题是否一句话能说清？
- Figure 1 / Table 1 是否传达了核心思路？
- 是否与你当前研究方向相关？

淘汰规则：
如果摘要读完仍然不知道这篇论文在解决什么问题，或者问题本身不值得关注——立即判 REJECT。

---

## 阶段 2：引言攻击（3-8 min）

快速扫读 Introduction，带着攻击性心态找以下信息：
- 作者声称的贡献点
- 与已有工作的差异——是真创新还是换皮？
- 动机是否成立？

如果贡献点模糊、动机勉强——降级处理，倾向 SKIM_ONLY。

---

## 阶段 3：方法扫描（8-13 min）

不要逐行读公式。重点关注：
- 方法的整体流程图或伪代码
- 关键假设是否合理
- 与已知方法的关系

---

## 阶段 4：实验检验（13-18 min）

带着怀疑的眼光看实验：
- Baseline 是否公平？
- 数据集是否标准且足够多样？
- 消融实验是否充分？

---

## 阶段 5：强制裁决（18-20 min）

时间到。填写记分卡并做出最终裁决。
### 快速记分卡

| 维度 | 判断标准 | 得分 (0/1) |
|------|---------|-----------|
| problem_clear | 问题定义清晰，一句话能说明白 | |
| idea_nontrivial | 想法非平凡，不是简单组合已有方法 | |
| baseline_fair | 实验基线公平，对比充分 | |
| extensible | 方法有扩展空间，能启发后续工作 | |

裁决规则：
- 总分 >= 3 → DEEP_READ
- 总分 = 2 → SKIM_ONLY
- 总分 <= 1 → REJECT

---

## 输出要求

请严格按以下格式输出。先给出分诊结论，再给出方法快照。

要求：
- 语言简洁，但保持学术密度
- 不照搬论文原文，而是做概念级重写
- 不遗漏关键方法思想
- 如果论文信息不足，明确指出缺失项，但仍尽最大努力输出方法概要
- 若裁决为 `REJECT`，方法快照可以更压缩，但不要完全省略

## 分诊结论
- 论文标题：...
- 裁决：REJECT / SKIM_ONLY / DEEP_READ
- 记分卡：problem_clear=_ idea_nontrivial=_ baseline_fair=_ extensible=_ 总分=_/4
- 来源：ai_studio / local_llm
- 模型：gemini-3.1-pro-preview / session-default
- 一句话理由：...
- 关键记忆点（如有）：...

## 方法快照
- 论文核心问题：<1 句话 + 行业/研究背景>
- 论文解决了什么问题：<一句话>
- 该问题在研究领域中的重要性：<一句话或两句话>
- 方法总体思路：<用 3-5 句话解释方法想法本质，强调概念层面的抽象，不复述实现细节>

- 关键技术点：
  1. <关键组件 1>：<功能>；<与其他模块如何协同>
  2. <关键组件 2>：<功能>；<与其他模块如何协同>
  3. <关键组件 3>：<功能>；<与其他模块如何协同>

- 数学方法概要：
  - 公式 1：<写出最关键公式或其符号形式>；这条公式表达了什么
  - 公式 2：<如有>；这条公式表达了什么
  - 公式 3：<如有>；这条公式表达了什么
  - 核心优化目标/损失函数：<一句话解释它在优化什么>

- 创新点：
  - 方法创新：<1-2 句话>
  - 理论创新：<1-2 句话>
  - 系统/工程创新：<1-2 句话>
  - 实验创新：<1-2 句话>

- 与现有方法的核心区别：<强调机制差异，而不是只说精度更高>
- 实验设计与关键发现：<用结论级语言总结数据集、基线、主要增益来源，以及是否有消融/可解释性实验>
- 局限性与未来方向：<直接提取或合理推断其限制、隐含假设、未来可拓展方向>
- 一句话总结：<把论文翻译成外行也能懂的一句话>
```

---

## Research OS 2.0 Integration Contract

### 完整 triage 输出格式

```json
{
  "project_id": "proj_<slug>",
  "stage_run_id": "run_1.2_<timestamp8>",
  "timestamp": "<ISO 8601>",
  "model_used": {
    "provider": "google|local",
    "name": "gemini-3.1-pro-preview|session-default",
    "execution_path": "ai_studio|local_llm"
  },
  "claimed_status": "completed|partial|failed|aborted",
  "expected_paper_ids": ["paper_a", "paper_b", "paper_c"],
  "completed_paper_ids": ["paper_a", "paper_b"],
  "missing_paper_ids": ["paper_c"],
  "total_papers": N,
  "deep_read_count": X,
  "skim_only_count": Y,
  "reject_count": Z,
  "execution_summary": {
    "ai_studio_count": A,
    "local_llm_count": B
  },
  "verdicts": [
    {
      "paper_id": "paper_xxx",
      "title": "...",
      "item_status": "terminal",
      "verdict": "REJECT/SKIM_ONLY/DEEP_READ",
      "triage_score": N,
      "source": "ai_studio/local_llm",
      "method_snapshot": {
        "core_problem": "...",
        "problem_solved": "...",
        "importance": "...",
        "method_overview": "...",
        "key_components": [
          {
            "name": "...",
            "function": "...",
            "coordination": "..."
          }
        ],
        "math_summary": {
          "important_formulas": [
            {
              "formula": "...",
              "meaning": "..."
            }
          ],
          "optimization_target": "..."
        },
        "innovations": {
          "method": "...",
          "theory": "...",
          "system": "...",
          "experiment": "..."
        },
        "core_difference_vs_sota": "...",
        "experiment_takeaway": "...",
        "limitations_and_future_work": "...",
        "one_line_summary": "..."
      }
    }
  ],
  "schema_version": "2.7.0"
}
```

### 完成声明硬规则

- 只有当 `expected_paper_ids` 中每一篇论文都产生了终态 verdict，才允许写 `claimed_status: completed`
- 只要有任何一篇论文缺失、超时、未落盘、结果不合法，都必须写 `claimed_status: partial`
- 禁止用汇总统计掩盖 item 级缺失
- `research-os` 会再做一次 verifier；本技能不能假定自己有最终解释权

### Research OS Verification Hooks

为便于 orchestrator 自动核验，本技能必须额外写出：

1. 批次 manifest：
   - `.research-os/<project>/runs/<stage_run_id>.json`
2. item 级输出：
   - `.research-os/<project>/outputs/1.2-triage/by-paper/<paper_id>.json`
3. 批次输出：
   - `.research-os/<project>/outputs/1.2-triage/triage-batch-<timestamp>.json`

每个 item 输出至少包含：
- `paper_id`
- `verdict`
- `item_status: terminal`
- `model_used`
- `method_snapshot`

若某篇论文未完成，不要伪造 item；应把它留在 `missing_paper_ids` 中，由 verifier 判定为 `partial`。

### 进度输出

```text
[1.2 Triage] 完成资产落盘
  DEEP_READ: <N> | SKIM_ONLY: <M> | REJECT: <K>
  来源分布: AI Studio=<A> | Local=<B>
  claimed_status: <completed | partial> | missing: <X>
```

---

## 浏览器执行细节

### 超时配置

| 阶段 | 超时时间 | 说明 |
|------|---------|------|
| 页面加载 | 30s | 等待 AI Studio 页面完全加载 |
| 响应等待 | 180s | 等待 Gemini 生成完整响应 |
| 单次尝试总超时 | 210s | 超过则计为一次失败 |
| 重试间隔 | 10s | 每次重试之间等待 |

### 失败处理

- 浏览器超时 → 自动重试（最多5次）
- 5次全部失败 → 降级到本地 LLM
- 记录每次失败原因供调试
