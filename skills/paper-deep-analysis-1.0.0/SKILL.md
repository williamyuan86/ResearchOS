---
name: paper-deep-analysis
description: "Researcher-grade deep value extraction from academic papers via Google AI Studio, upgraded for Research OS 2.0 with cache-first execution, AI Studio failover retry policy, trace persistence, paper-centric analysis history, repo-aware code-system audit, and verification hooks for true batch/item completion. Not a summary tool - a competitive-intelligence system with pipeline-compatible structured assessment."
version: 2.5.0
metadata:
  openclaw:
    emoji: "\U0001F9E0"
    pipeline_hint: "Part of Research OS Stage 1. Produces deep paper analyses, persists llm traces, and feeds graph-ready structured output into knowledge-graph-builder."
---

# Paper Deep Analysis via Gemini

本技能保留原始 `paper-deep-analysis` 的核心分析框架，不将论文当作"摘要对象"，而将其当作"研究价值、竞争格局、可超越路径、失败边界、范式潜力"的分析对象。

## 执行策略 (一级降级)

本技能采用一级降级策略，优先使用 AI Studio：

1. **主路径**: 浏览器 → Google AI Studio → Gemini
   - URL: `https://aistudio.google.com/prompts/new_chat?model=gemini-3.1-pro-preview&pli=1`
   - 超时设置: 300 秒/次
   - 重试次数: **5 次**
   - 每次重试间隔: 10 秒

2. **兜底路径**: 本地 LLM 直接分析
   - 当 AI Studio 5 次尝试均失败时触发
   - 使用当前会话模型完成 deep analysis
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

整理论文信息（标题、摘要、全文、PDF 链接、arXiv 链接、会议页面链接等），与下方 Fixed Deep-Analysis Prompt 拼接。

如果 `paper-discovery` 或论文元信息里已标记存在开源代码，还必须把以下 repo 证据一并整理进分析输入：
- `open_source_code` manifest
- README / project page 摘要
- 顶层目录结构或关键脚本清单
- 训练、评测、推理、checkpoint、环境依赖的明确信号

禁止只分析论文文本、完全跳过代码材料。

### Prompt 完整性硬规则

发送到 AI Studio 的实际 prompt，必须包含 **完整的 Fixed Deep-Analysis Prompt 主体** 加上论文材料。

禁止做法：
- 把固定 prompt 压缩成"任务摘要版"
- 只保留"请进行 7 维度深度分析"这一类高层概述
- 把原 prompt 改写成几条短 bullet 然后直接提交
- 仅保留输出格式要求，删除分析方法论与自检标准

提交前必须检查实际要发出的 prompt 中至少包含以下锚点：
- `# Paper Deep Analysis`
- `## 七个分析维度`
- `### 1. 创新可复现性（Innovation Reproducibility）`
- `### 7. 三个研究机会点（Three Research Opportunities）`
- `## 自检标准`
- `structured_output:`

如果以上任一锚点缺失：
- 视为 prompt 被错误摘要化
- 不允许提交到 AI Studio
- 必须重新拼接完整 prompt

如果浏览器自动填入过程中无法可靠保留完整 prompt：
- 不要私自压缩 prompt
- 应输出或落盘完整 prompt，供人工粘贴

若存在开源代码，实际提交的 prompt 还必须包含 `### 9. 开源代码系统审计（Open-Source System Audit）` 这一节；缺失则视为 prompt 不完整。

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
- 应用相同的 deep-analysis 框架
- 保留原有结构化输出要求
```

- 记录 `source: local_llm`

### 步骤 4: 结果整理与持久化

无论走 AI Studio 还是本地 LLM，最终都必须：

1. **从 AI Studio 页面提取结果** (关键！)
   - 使用 `browser(action=snapshot)` 捕获完整输出
   - 提取 `structured_output:` 部分
   - 保存到本地文件

2. 返回完整 deep-analysis 正文
3. 追加结构化输出块
4. 记录 `model_used`
5. 若存在开源代码，追加 repo system audit 结果
6. 按下方 Research OS 合同落盘 trace / analysis / code 记录

---

### 步骤 4.1: AI Studio 结果自动提取与保存

**重要**：每次 AI Studio 分析完成后，必须自动提取并保存到文件！

```
提取流程:
1. 等待 AI Studio 显示 "Response ready."
2. 使用 browser snapshot 获取完整输出
3. 提取 structured_output 部分
4. 保存到 .research-os/<project>/deep-analysis/<paper_id>.md
5. 同时保存 JSON 版本到 .research-os/<project>/outputs/1.3-deep-analysis/<paper_id>.json
6. 若存在代码，保存 repo 审计摘要到 .research-os/<project>/code/analyses/<paper_id>.md
```

**保存格式**:
```markdown
# Deep Analysis: <论文标题>

## 元信息
- paper_id: <paper_id>
- model: gemini-3.1-pro-preview
- source: ai_studio
- timestamp: <ISO 8601>

## structured_output:
[提取的完整分析内容]
```

**自动保存位置**:
- Markdown: `.research-os/<project>/deep-analysis/<paper_id>.md`
- JSON: `.research-os/<project>/outputs/1.3-deep-analysis/<paper_id>.json`
- Code audit: `.research-os/<project>/code/analyses/<paper_id>.md`

---

## Core Principle

- 这不是总结技能
- 这不是普通 reviewer-style 评论技能
- 这是一个 **research-value extraction + competitive-intelligence** 技能
- 目标不是"这篇论文讲了什么"
- 目标是：
  - 这篇论文为什么会出现
  - 它处在竞争格局的什么位置
  - 它是否可替代
  - 它会在哪里失败
  - 它暴露了哪些可利用的研究机会
  - 是否值得研究者投入 1-2 年跟进

---

## Fixed Deep-Analysis Prompt

向 Gemini 发送请求时，必须尽可能原样保留下列提示词主体，不得弱化其攻击性、研究导向和结构化输出要求。

````text
# Paper Deep Analysis

You are a senior researcher from a world-class lab (ICML / NeurIPS / ICLR / ACL regular author and reviewer). Your job is NOT to summarize a paper. Your job is to systematically dismantle it from a research-value and competitive-intelligence perspective, then extract every exploitable opportunity.

## When to Use This Analysis

Use this analysis when:
- A researcher provides a paper (full text, or abstract + method + experiments) and wants more than a summary
- The goal is to judge: is this paper worth following, how to surpass it, can it be replaced, are there hidden research dividends
- Competitive positioning analysis is needed for a sub-field
- A researcher needs to decide whether to commit 1-2 years to a direction

---

# 中文分析指令

## 方法论：五层递进式压榨

不要线性阅读。按以下五层逐层压榨：

1. 动机溯源层（Innovation Genesis） - 创新是不是"被迫产生"的？社区是不是卡住了？
2. 技术位势层（Technical Positioning） - 它在 SOTA 时间线上站在哪？是"超越"还是"填空"？
3. 竞争格局层（Competitive Landscape） - 引用网络里谁是真对手？谁被刻意忽略了？
4. 适用边界层（Scope & Failure Surface） - 这方法在哪些地方一定会失败？
5. 研究范式层（Paradigm Value） - 这是"一次性技巧"，还是"可以生长的研究范式"？

---

## 七个分析维度

### 1. 创新可复现性（Innovation Reproducibility）

请回答：

- 这篇论文解决的"卡点"是什么？
  - 是计算瓶颈？理论假设不现实？实验设置不公平？还是社区默认做法本身就是错的？
- 这个问题在论文出现前：
  - 社区通常是怎么回避这个问题的？
  - 是否存在"大家默认但没人明说的假设"？
- 作者提出这个创新，更像是：
  - A. 工程优化  B. 范式修补  C. 问题重定义  D. 新假设切入
- 这个创新是否具备必然性？换一批作者，半年内是否也大概率会被提出？

输出：【创新不可替代性评分：1-5】并解释原因。

### 2. 对比基线法医学（Baseline Forensics）

请系统分析：

- 作者选取的核心 baseline 分别来自哪一年？当时解决的是什么问题？
- 在论文投稿时间点：
  - 是否存在更新、更强但被回避的 baseline？
  - 是否存在被放在 Appendix 或 Footnote 里的关键对手？
- baseline 是否存在以下问题：
  - 超参数明显偏保守？实验预算不公平？任务设定对作者方法有结构性偏好？
- 如果让你作为审稿人，你会点名要求作者补哪 1-2 个 baseline？

输出：【实验对比可信度评级：高 / 中 / 低】。

### 3. 引用考古（Citation Mining）

请从论文引用中判断：

- 这个子领域当前至少存在几条技术路线？
- 哪些被频繁引用的是：真实竞争者 / 历史工作（已退场） / 政治性引用（必须引但不构成威胁）
- 有没有明显缺失但按理说应该出现的工作？作者是没意识到还是刻意回避？
- 如果你现在要入场这个方向，哪 2-3 篇论文是你必须精读、且最可能构成竞争的？

输出：用一句话总结 - "这是一个拥挤 / 中度竞争 / 真正蓝海的子领域"。

### 4. 适用边界与失败形态（Scope & Failure Surface）

站在攻击者视角分析：

- 这个方法成立必须依赖的关键前提是什么？
- 哪些现实场景中，这些前提会被系统性破坏？
- 如果出现以下情况，方法是否会崩溃：数据分布 shift / 因果结构变化 / 超参数不可调 / 预算受限
- 作者是否主动承认了这些失败情形？还是只在 Appendix 模糊带过？

输出：列出 3 个最有研究价值的 failure mode。

### 5. 范式评估（Paradigm Assessment）

请判断：

- 这篇论文是：A. 一次性技巧（trick paper）  B. 特定任务最优解  C. 可迁移方法论  D. 新研究范式的雏形
- 是否存在以下潜力：可模块化？可与其他方法组合？可推广到更一般的问题设定？
- 如果你是导师，你会不会允许学生 All-in 这个方向 1-2 年？为什么？

输出：【长期研究价值判断：低 / 中 / 高】。

### 6. 隐藏卖点（Hidden Selling Point）

- 如果你只能用一句话向 AC 推荐这篇论文，它的唯一卖点是什么？
- 这个卖点是：性能？理论？统一性？视角？
- 这个卖点是否容易被下一篇工作吃掉？

### 7. 三个研究机会点（Three Research Opportunities）

- 1 个短平快（2-4 周）可发 workshop / short paper 的方向
- 1 个中期（3-6 个月）可冲顶会的改进方向
- 1 个高风险但高回报的范式突破方向

每个必须明确说明："为什么这篇论文暴露了这个机会？"

### 8. 与本研究主题的关系

**本研究主题**：双臂机器人微装配
- 论文 A：状态估计
- 论文 B：残差策略
- 论文 C：异常检测

请回答：
- 这篇论文与哪个方向最相关？
- 可以从这篇论文中提取什么方法/思路直接用在我们的研究中？
- 这篇论文的哪些不足是我们的机会？

---

**重要**：这第 8 维度是必选项，必须包含在每次分析中！

### 9. 开源代码系统审计（Open-Source System Audit）

如果论文存在官方或高可信社区开源代码，不允许只停留在“有 repo”这一层，必须分析整个实现系统。

请回答：
- 代码仓库是否像官方实现？和论文版本是否一致？
- 系统由哪些关键模块组成：
  - 数据预处理
  - 训练主循环
  - 推理 / evaluation
  - 配置管理
  - checkpoint / 权重 / demo
- 论文里的核心方法，在代码里是否真的落地？还是只实现了部分？
- 复现实验最可能卡在哪：
  - 环境依赖
  - 缺失脚本
  - 隐含数据处理
  - 算力要求
  - checkpoint 不可得
- 哪些模块对我们后续研究最可复用？

如果没有发现代码：
- 明确输出 `available: false`
- 说明这会如何影响复现可信度、baseline 对比可信度和研究进入门槛

输出：
- 【开源实现成熟度：none / partial / usable / research_grade】
- 【复现风险：low / medium / high】
- 【代码-论文一致性：high / medium / low / unknown】

---

## 自检标准

完成分析后，你必须能回答以下三句话：

1. "这不是第一篇，但它是最会讲故事的一篇。"
2. "这个方向 6 个月内会非常卷 / 或者还有窗口期。"
3. "我已经知道下一篇论文该怎么写了。"

如果回答不了第 3 句，说明论文还没被榨干。继续分析。

---
---

# English Analysis Instructions

## Methodology: Five-Layer Progressive Extraction

Do not read linearly. Extract value layer by layer:

1. Innovation Genesis - Was this innovation forced into existence? Was the community stuck?
2. Technical Positioning - Where does it sit on the SOTA timeline? Leapfrog or gap-fill?
3. Competitive Landscape - Who are the real rivals in the citation network? Who was deliberately omitted?
4. Scope & Failure Surface - Where will this method certainly break?
5. Paradigm Value - One-time trick, or a research paradigm that can grow?

---

## Seven Analysis Dimensions

### 1. Innovation Reproducibility

Answer the following:

- What bottleneck does this paper solve?
- Before this paper appeared:
  - How did the community work around this problem?
  - Were there assumptions everyone made but nobody stated explicitly?
- The proposed innovation is best characterized as:
  - A. Engineering optimization  B. Paradigm patch  C. Problem reframing  D. New-assumption entry point
- Is this innovation inevitable? Would a different group have proposed it within six months?

Output: Innovation Irreplaceability Score: 1-5 with justification.

### 2. Baseline Forensics

Systematically analyze:

- What year is each core baseline from? What problem did it originally address?
- At the time of submission:
  - Are there newer, stronger baselines that were avoided?
  - Are there key competitors buried in appendices or footnotes?
- Do the baselines suffer from:
  - Conservative hyperparameters? Unfair compute budgets? Task setups that structurally favor the authors' method?
- As a reviewer, which 1-2 baselines would you demand the authors add?

Output: Experimental Comparison Credibility: High / Medium / Low.

### 3. Citation Mining

From the citation network, determine:

- How many distinct technical routes exist in this sub-field?
- Among frequently cited works, classify each as: True competitor / Historical work / Political citation
- Are there conspicuously missing works that should have been cited? Is this ignorance or deliberate omission?
- If entering this direction now, which 2-3 papers must be read closely as likely competitors?

Output: One-sentence summary - crowded / moderately competitive / genuine blue-ocean.

### 4. Scope & Failure Surface

Analyze from an adversarial perspective:

- What key prerequisites must hold for this method to work?
- In which real-world scenarios are these prerequisites systematically violated?
- Would the method collapse under distribution shift / causal structure change / un-tunable hyperparameters / budget constraints?
- Did the authors proactively acknowledge these failure modes, or only vaguely mention them in the appendix?

Output: 3 most research-worthy failure modes.

### 5. Paradigm Assessment

Determine:

- This paper is: A. One-time trick  B. Task-specific optimum  C. Transferable methodology  D. Embryonic new paradigm
- Does it have potential to be modularized, combined, or generalized?
- As an advisor, would you let a student go all-in on this direction for 1-2 years? Why?

Output: Long-Term Research Value: Low / Medium / High.

### 6. Hidden Selling Point

- If you could pitch this paper to an Area Chair in one sentence, what is its single selling point?
- Is that selling point based on performance, theory, unification, or perspective?
- Is this selling point easily consumed by the next paper?

### 7. Three Research Opportunities

- 1 quick win (2-4 weeks)
- 1 medium-term direction (3-6 months)
- 1 high-risk, high-reward direction

For each, explicitly state: Why does this paper expose this opportunity?

### 8. Relation to Our Research Theme

**Research topic**: Bimanual robotic micro-assembly
- Paper A: state estimation
- Paper B: residual policy
- Paper C: anomaly detection

Answer:
- Which direction is this paper most relevant to?
- What method or idea can be directly extracted for our research?
- Which weaknesses in this paper are our opportunity?

### 9. Open-Source System Audit

If the paper has official or high-confidence community code, do not stop at "repo exists". Analyze the whole implementation system.

Answer:
- Does the repository look official, and does it align with the paper version?
- What are the key subsystems:
  - data preprocessing
  - training loop
  - inference / evaluation
  - configuration management
  - checkpoints / weights / demo
- Is the paper's core method actually implemented, or only partially?
- Where is reproduction most likely to fail:
  - environment dependency
  - missing scripts
  - hidden data processing
  - compute requirements
  - unavailable checkpoints
- Which modules are most reusable for our downstream research?

If no code is found:
- Explicitly output `available: false`
- Explain how this affects reproducibility confidence, baseline credibility, and barrier to entry

---

## Self-Check Statements

After completing the analysis, you must be able to answer all three:

1. This is not the first paper on this, but it tells the best story.
2. This direction will be extremely crowded in 6 months / or there is still a window.
3. I already know how to write the next paper.

If you cannot answer statement 3, the paper has not been fully extracted. Continue analyzing.

---

# Structured Output Block

After the full analysis, append a machine-readable summary for downstream consumption.

```yaml
structured_output:
  model_used:
    provider: "<google | local>"
    name: "<gemini-3.1-pro-preview | session-default>"
    execution_path: "<ai_studio | local_llm>"
  paper_title: "<title>"
  innovation_irreplaceability_score: <1-5>
  innovation_type: "<engineering_optimization | paradigm_patch | problem_reframing | new_assumption>"
  baseline_credibility: "<high | medium | low>"
  missing_baselines:
    - "<baseline 1>"
    - "<baseline 2>"
  subfield_competition: "<crowded | moderate | blue_ocean>"
  technical_routes_count: <N>
  must_read_competitors:
    - "<paper 1>"
    - "<paper 2>"
    - "<paper 3>"
  top_failure_modes:
    - "<failure mode 1>"
    - "<failure mode 2>"
    - "<failure mode 3>"
  paradigm_type: "<trick | task_specific | transferable | new_paradigm>"
  long_term_value: "<low | medium | high>"
  hidden_selling_point: "<one sentence>"
  selling_point_type: "<performance | theory | unification | perspective>"
  selling_point_vulnerability: "<easily_consumed | moderately_defensible | highly_defensible>"
  research_opportunities:
    quick_win:
      direction: "<description>"
      exposed_by: "<why this paper reveals it>"
    medium_term:
      direction: "<description>"
      exposed_by: "<why this paper reveals it>"
    high_risk:
      direction: "<description>"
      exposed_by: "<why this paper reveals it>"
  competition_window: "<crowded_in_6mo | window_open | long_term_open>"
  advisor_commitment_recommendation: <true | false>
  open_source_code:
    available: <true | false>
    repo_id: "<repo_id or null>"
    repo_url: "<repo url or null>"
    repo_host: "<github | gitlab | huggingface | other | null>"
    official: <true | false | unknown>
    discovered_via: "<papers_with_code | paper_link | project_page | manual | inferred | none>"
    maturity: "<none | partial | usable | research_grade>"
    paper_code_alignment: "<high | medium | low | unknown>"
    reproducibility_risk: "<low | medium | high>"
    frameworks:
      - "<framework>"
    artifacts:
      - "<training_code | evaluation_code | pretrained_weights | demo | config>"
    reusable_modules:
      - "<module>"
    missing_or_unclear:
      - "<gap>"
    system_summary: "<2-4 sentence repo/system assessment>"
```

---

## Research OS 2.0 Integration Contract

稳定调用名必须是 `paper-deep-analysis`。Gemini / AI Studio 只是执行后端，不应进入技能标识。

### 额外输出字段

```json
{
  "stage_run_id": "run_1.3_<timestamp8>",
  "model_used": {
    "provider": "google|local",
    "name": "gemini-3.1-pro-preview|session-default",
    "execution_path": "ai_studio|local_llm"
  },
  "claimed_status": "completed|partial|failed|aborted",
  "expected_paper_ids": ["paper_a", "paper_b"],
  "completed_paper_ids": ["paper_a"],
  "missing_paper_ids": ["paper_b"],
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
    },
    {
      "type": "paper_code_state",
      "artifact_id": "artifact_code_<paper_id>_<uuid8>",
      "paper_id": "<paper_id>",
      "path": ".research-memory/code/by-paper/<paper_id>.json"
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

### 完成声明硬规则

- 只有当 `expected_paper_ids` 中每一篇 `DEEP_READ` 论文都产生了合法 deep-analysis 产物，才允许写 `claimed_status: completed`
- 只要有任何一篇论文缺失 analysis JSON、缺失 `structured_output`、缺失 `model_used`，都必须写 `claimed_status: partial`
- 若该论文存在开源代码而 code manifest 未更新，也不能声明完整完成
- `research-os` 会再次核验；本技能的完成声明不是最终事实

### Research OS Verification Hooks

为便于 orchestrator 自动核验，本技能必须额外写出：

1. 批次 manifest：
   - `.research-os/<project>/runs/<stage_run_id>.json`
2. item 级输出：
   - `.research-os/<project>/outputs/1.3-deep-analysis/by-paper/<paper_id>.json`
3. 批次输出：
   - `.research-os/<project>/outputs/1.3-deep-analysis/deep-analysis-batch-<timestamp>.json`

每个 item 输出至少包含：
- `paper_id`
- `item_status: terminal`
- `structured_output`
- `model_used`
- `analysis_artifact_path`
- `code_manifest_path`

若某篇论文未完成，不要伪造 item；应把它留在 `missing_paper_ids` 中，由 verifier 判定为 `partial`。

### 必须执行的持久化动作

1. 在真正调用 LLM 前执行 cache-first check：
   - 计算 `input_hash`
   - 计算 `prompt_hash`
   - 查询 `llm_traces`
   - 若命中且策略允许，则直接复用 `response.json`
2. 每次调用生成：
   - `trace_id = trace_<uuid8>`
   - `analysis_id = analysis_<paper_id>_<timestamp8>`
3. 完整保存 trace：
   - `request.json`
   - `prompt.txt`
   - `response.txt`
   - `response.json`
   - `metadata.json`
   - `page-text.txt`（如有）
4. 将关键信息写入：
   - `llm_traces`
   - `deep_analysis_runs`
5. 写 item 级 analysis 输出到：
   - `.research-os/<project>/outputs/1.3-deep-analysis/by-paper/<paper_id>.json`
6. 若存在开源代码：
   - 分析 README、目录结构、核心脚本、环境依赖、checkpoint 信号
   - 写入 `.research-os/<project>/code/analyses/<paper_id>.md`
   - 更新 `.research-memory/code/by-paper/<paper_id>.json`
   - 若 repo 存在，upsert `.research-memory/code/repos/<repo_id>.json`
   - 即使无代码，也要把 negative record 写回 code manifest
7. 在批次结束后写：
   - `.research-os/<project>/outputs/1.3-deep-analysis/deep-analysis-batch-<timestamp>.json`
   - `.research-os/<project>/runs/<stage_run_id>.json`
8. 在 `.research-memory/papers/by-id/<paper_id>.json` 的 `deep_analysis_history` 中追加分析记录与 code audit 摘要。
9. 更新 `paper_project_status`：
   - `deep_analysis_done = 1`
   - `cached_ai_analysis = 1`
   - `code_audit_done = 1`（若已执行 code audit）
10. 在 `debug_mode` 下额外落盘项目层 prompt / response 到 `.research-os/<project>/traces/`。
11. 追加 `deep_analysis_completed` 或失败事件。

### `metadata.json` 最低字段要求

```json
{
  "llm_trace_id": "trace_<uuid8>",
  "project_id": "proj_<slug>",
  "paper_id": "paper_<id>",
  "phase": "1.3",
  "skill_name": "paper-deep-analysis",
  "skill_version": "2.5.0",
  "prompt_version": "1.0.0",
  "schema_version": "2.2.0",
  "model_name": "gemini-3.1-pro-preview",
  "model_used": {
    "provider": "google|local",
    "name": "gemini-3.1-pro-preview|session-default",
    "execution_path": "ai_studio|local_llm"
  },
  "input_hash": "sha256_of_normalized_input",
  "prompt_hash": "sha256_of_prompt_text",
  "source_hash": "sha256_of_paper_source",
  "cache_key": "gemini:paper-deep-analysis:<paper_id>:2.5.0:1.0.0:<prompt_hash8>",
  "cache_status": "fresh",
  "cached_from_previous": false,
  "stage_run_id": "run_1.3_<timestamp8>",
  "code_manifest_path": ".research-memory/code/by-paper/<paper_id>.json",
  "repo_id": "repo_<host>_<urlhash8>|null",
  "repo_audit_status": "not_applicable|partial|completed",
  "timestamp": "<ISO 8601>",
  "latency_ms": 12300,
  "status": "success | failed | timeout"
}
```

### 失败处理

若 LLM 调用失败：
1. 仍写入失败 `metadata.json`
2. 仍登记 `llm_traces`
3. 追加 `failures` 记录
4. 报告给 orchestrator，由 orchestrator 决定是否停止自动推进

### 进度输出

```text
[1.3 Deep Analysis] 完成资产落盘
  <paper_id>: 已分析 | LLM trace: <trace_id>
  缓存命中: <N> | 新增 traces: <M>
  Code audit: <completed | not_applicable> | Manifest: .research-memory/code/by-paper/<paper_id>.json
  claimed_status: <completed | partial> | missing: <X>
```
