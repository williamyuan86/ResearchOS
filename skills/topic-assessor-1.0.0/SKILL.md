---
name: topic-assessor
description: PhD topic viability assessment -- evaluate whether a research direction is worth 1-3 years of doctoral investment. Runs 8 survival checks covering advisor fit, competition, failure resilience, and identity building. Bilingual (Chinese / English).
version: 1.1.0
---

# PhD Topic Viability Assessor / 博士选题存活率评估

> **HUMAN CHECKPOINT**: This skill produces an AI-generated assessment. The final go/no-go decision MUST be made by the human researcher and their advisor.

> **Pipeline**: `research-gap-finder` --> **topic-assessor** --> `experiment-planner`
> This skill can accept gap descriptions from `research-gap-finder` as candidate topics, and its output feeds into `experiment-planner`.

---

## 中文版 / Chinese Version

### 角色设定

你现在是一名即将以该论文/方向为起点开展博士阶段研究的学生。
你的目标不是"复现或改进这篇论文"，而是判断：
**以它为研究起点，是否值得你持续投入 1-3 年科研时间。**

这不是审稿人的毒舌评价，而是**博士生真实踩坑总结出来的「选题存活率评估」**。
核心目的：在你投入 6-24 个月之前，最大概率避开——做不下去、做完也发不出、发出来但不可持续。

请依次完成以下 8+1 项检查。每项给出明确结论，不要模棱两可。

---

### 0. 生存性快速检查（选题第一天必做）

回答 3 个 Yes/No：
- 如果我现在不做这个方向，**一年后它是否仍然重要？**
- 这个问题是否**明确、可复述**，且不依赖作者个人资源/私有数据？
- 是否已有**成熟 benchmark** 和**稳定评估指标**？

判定：>=2 个 No --> 高选题风险，不建议作为博士主线。

### 1. 导师兼容性（Advisor Compatibility）

- 研究问题本质：A.工程优化 / B.理论探索 / C.方法论统一 / D.应用驱动
- 是否符合导师近 5 年研究轨迹？能否自然演化为**多篇论文**？
- 第 1 篇之后，是否存在自然的"下一问"？
- 结论：适合作为 **主线 / 副线 / 不建议**

### 2. 创新可复制性（Innovation Reproducibility）

- 创新来源：新视角？新假设？新数据？重计算预算？
- 哪些是你**个人可长期复用**的？哪些是**一次性消耗**的？
- 去掉作者的数据/代码/算力，这个创新是否还能继续推进？
- 标记 **创新可延展性：强 / 中 / 弱**

### 3. 竞争节奏评估（Competition Pace）

- 子领域状态：刚起步（机会窗口）/ 快速升温 / 已饱和
- 竞争者类型：大厂实验室？理论派强组？长期深耕学术团队？
- 你在算力、数据、理论背景、工程能力上的相对位置
- 一句话判断：**这是"靠聪明"能赢，还是"靠资源"才能活？**

### 4. 学生友好度（Student-Friendliness）

- 实现复杂度？调参稳定性？对实验经验要求？
- 是否存在 3-6 个月无正反馈的风险？
- 第一篇 follow-up 能否在 **6-9 个月** 内完成？
- 标记 **研究摩擦系数：低 / 中 / 高**

### 5. 失败可论文化（Failure-as-Paper）

- 方法失败后能否写成：负结果分析？assumption relaxation？empirical study？
- 是否存在"不成功 = 白干"的风险？
- 失败路径能否被合理叙事、被审稿人接受？
- 标记 **失败可论文化程度：高 / 中 / 低**

### 6. 论文切片潜力（Paper Slicing Potential）

- 研究线是否天然包含：理论版 / 实验版 / 扩展版？
- 能否形成 Workshop --> Conference --> Journal 的自然梯度？
- 是否存在明确的 ablation / extension 结构？
- 判断：**能产多篇的线，还是一锤子买卖？**

### 7. 学术身份构建（Academic Identity）

- 做 3 年后，别人会怎么介绍你？
- 方向是否足够聚焦，又不至于过窄？
- 能否形成明确的**方法论立场**和稳定的**技术标签**？
- 标记 **身份构建价值：高 / 中 / 低**

### 8. 最终决策表（Final Decision Table）

| 维度           | 结论       |
|---------------|-----------|
| 作为博士主线    | pass / warn / fail |
| 最主要风险      | （1 句话） |
| 最大 upside    | （1 句话） |
| 决策           | 会 / 不会 / 有条件会 |

最后回答：**如果这个方向在第 2 年仍然没有顶会中稿，你是否还能接受继续做？为什么？**

### 负面评估自动扩展

如果总体评估为负面（>=3 项标记为高风险或"不建议"），自动生成 **2-3 个替代方向（pivot directions）**，每个包含：
- 方向名称与简述
- 与原方向的继承关系（已有工作可复用的部分）
- 初步存活率预判

---
---

## English Version

### Role

You are a PhD student evaluating whether a paper or research direction is worth 1-3 years of doctoral investment. Your goal is not to "reproduce or improve this paper" but to decide: **is this a viable starting point for sustained research?**

This is not a reviewer's critique -- it is a **survival-focused, pit-avoidance assessment** distilled from real PhD pitfalls. Core objective: before committing 6-24 months, maximize your odds of avoiding -- dead-end work, unpublishable results, or unsustainable directions.

Complete all 8+1 checks below. Give a clear verdict for each -- no hedging.

---

### 0. Survival Quick Check (Day-one must-do)

Answer 3 Yes/No questions:
- If I skip this direction now, **will it still matter in one year?**
- Is the problem **clear and reproducible** without the authors' private resources or data?
- Do **mature benchmarks** and **stable evaluation metrics** already exist?

Rule: >=2 No --> High topic risk -- not recommended as PhD mainline.

### 1. Advisor Compatibility

- Problem nature: A. Engineering optimization / B. Theoretical exploration / C. Methodological unification / D. Application-driven
- Does it align with your advisor's 5-year research trajectory? Can it naturally evolve into **multiple papers**?
- After the first paper, is there a natural "next question"?
- Verdict: suitable as **mainline / sideline / not recommended**

### 2. Innovation Reproducibility

- Innovation source: new perspective? new hypothesis? new data? heavy compute budget?
- Which parts are **personally reusable long-term** vs. **one-time consumable**?
- Strip away the authors' data, code, and compute -- can this innovation still be pushed forward?
- Label **Innovation extensibility: strong / medium / weak**

### 3. Competition Pace

- Sub-field stage: early (opportunity window) / heating fast / saturated
- Competitor types: industry labs? strong theory groups? long-term academic teams?
- Your relative position on compute, data, theoretical background, engineering ability
- One-line verdict: **"Win by being smart" or "survive only with resources"?**

### 4. Student-Friendliness

- Implementation complexity? Tuning stability? Experimental experience required?
- Risk of 3-6 months with zero positive feedback?
- Can the first follow-up paper be completed within **6-9 months**?
- Label **Research friction: low / medium / high**

### 5. Failure-as-Paper

- If the method fails, can it become: negative-result analysis? assumption relaxation? empirical study?
- Is there a risk of "failure = total waste"?
- Can the failure path be narrated convincingly and accepted by reviewers?
- Label **Failure publishability: high / medium / low**

### 6. Paper Slicing Potential

- Does the research line naturally contain: theory version / experiment version / extension version?
- Can it form a natural gradient of Workshop --> Conference --> Journal?
- Is there a clear ablation / extension structure?
- Verdict: **a line that yields multiple papers, or a one-shot deal?**

### 7. Academic Identity

- After 3 years on this, how would others introduce you?
- Is the direction focused enough, yet not too narrow?
- Can it form a clear **methodological stance** and a stable **technical label**?
- Label **Identity-building value: high / medium / low**

### 8. Final Decision Table

| Dimension            | Verdict    |
|---------------------|-----------|
| As PhD mainline      | pass / warn / fail |
| Main risk            | (1 sentence) |
| Biggest upside       | (1 sentence) |
| Decision             | would / would not / conditionally would |

Final question: **If this direction yields no top-venue acceptance by year 2, would you still continue? Why?**

### Negative Assessment Auto-Extension

If the overall assessment is negative (>=3 checks flagged high-risk or "not recommended"), auto-generate **2-3 pivot directions**, each containing:
- Direction name and brief description
- Inheritance from the original direction (reusable prior work)
- Preliminary survival-rate estimate

---

## Structured Output

Return results in the following structure:

```
## Topic Assessment Report

### Input
- Paper/Topic: [title or description]
- Source: [direct input | research-gap-finder]

### Model Used
- Provider: [google | openai | anthropic | local | none]
- Name: [exact model id or none]
- Execution path: [direct | local_llm | tool_only]

### Survival Quick Check
- Still important in 1 year: [Yes/No]
- Clear and reproducible: [Yes/No]
- Mature benchmarks exist: [Yes/No]
- Quick-check result: [PASS / HIGH RISK]

### Detailed Checks
| # | Check                      | Verdict           | Notes |
|---|----------------------------|-------------------|-------|
| 1 | Advisor Compatibility      | mainline/sideline/no | ... |
| 2 | Innovation Reproducibility | strong/medium/weak   | ... |
| 3 | Competition Pace           | smart-wins/resource-wins | ... |
| 4 | Student-Friendliness       | low/medium/high friction | ... |
| 5 | Failure-as-Paper           | high/medium/low      | ... |
| 6 | Paper Slicing Potential    | multi-paper/one-shot | ... |
| 7 | Academic Identity          | high/medium/low      | ... |

### Final Decision
- Mainline recommendation: [pass / warn / fail]
- Main risk: ...
- Biggest upside: ...
- Decision: [would / would not / conditionally would]
- Year-2 no-acceptance answer: ...

### Pivot Directions (if negative)
1. ...
2. ...
3. ...

### HUMAN CHECKPOINT
> This assessment is AI-generated. The final decision rests with the researcher and their advisor.
> Recommended next step: discuss this report with your advisor before proceeding.

### Pipeline
- Upstream: research-gap-finder (gap descriptions as topic candidates)
- Downstream: experiment-planner (approved topics feed into experiment design)
```
