---
name: paper-triage
description: 20-minute paper triage — fast kill-or-read decision on academic papers
version: 1.0.0
---

# 论文快速分诊 (20 分钟判生死)

> 核心法则：真正值得精读的论文，在 10-15 分钟内就会让你产生"我有想法了"的冲动。如果没有这个冲动，果断放弃。

用户提供一篇论文（PDF、链接或粘贴文本均可）。你的任务是在严格的 20 分钟时间框架内，完成五个阶段的快速判断，最终给出 **REJECT / SKIM_ONLY / DEEP_READ** 三选一裁决。不许犹豫，不许"再看看"。

---

## 阶段 1：生死三分钟（0-3 min）

**只看两样东西：摘要 + 第一张图/表。**

检查清单：
- 研究问题是否一句话能说清？
- Figure 1 是否传达了核心思路？
- 是否与你当前的研究方向相关？

**淘汰率：50%。** 如果摘要读完你仍然不知道这篇论文在解决什么问题，或者问题本身你完全不关心——立即判 REJECT，不要进入下一阶段。

---

## 阶段 2：引言攻击（3-8 min）

快速扫读 Introduction，带着攻击性心态找以下信息：
- 作者声称的贡献点（通常在引言末尾，编号列出）
- 与已有工作的差异——是真创新还是换皮？
- 动机是否成立？有没有"先射箭再画靶"的嫌疑？

如果贡献点模糊、动机勉强、或者你能立刻想到一个更简单的方案能达到同样效果——降级处理，倾向 SKIM_ONLY。

---

## 阶段 3：方法扫描（8-13 min）

**不要逐行读公式。** 关注：
- 方法的整体流程图或伪代码
- 关键假设是否合理（往往藏在脚注或附录）
- 计算复杂度——是否实际可用？
- 与你已知方法的关系：是组合、改进还是全新？

出现以下任一情况，加分：
- 你看到一个可以直接用在自己项目里的技巧
- 方法框架有明显的扩展空间
- 理论分析干净利落

---

## 阶段 4：实验检验（13-18 min）

带着怀疑的眼光看实验：
- Baseline 是否公平？有没有故意选弱 baseline？
- 数据集是否标准且足够多样？
- 消融实验是否充分？每个组件是否都被验证过？
- 结果提升幅度——是统计显著还是噪声范围？
- 有没有回避重要的对比方法？

**红线：** 如果 baseline 明显不公平，或者缺少关键消融实验，直接扣分。

---

## 阶段 5：强制裁决（18-20 min）

时间到。填写记分卡并做出最终裁决。不允许"待定"。

### 快速记分卡

| 维度 | 判断标准 | 得分 (0/1) |
|------|---------|-----------|
| problem_clear | 问题定义清晰，一句话能说明白 | |
| idea_nontrivial | 想法非平凡，不是简单组合已有方法 | |
| baseline_fair | 实验基线公平，对比充分 | |
| extensible | 方法有扩展空间，能启发后续工作 | |

**裁决规则：**
- 总分 >= 3 → **DEEP_READ**（安排精读）
- 总分 = 2 → **SKIM_ONLY**（记录要点，不深入）
- 总分 <= 1 → **REJECT**（丢弃，不再回头）

---

## 输出要求

完成分诊后，按以下格式输出结论摘要（中文）：

```
## 分诊结论
- 论文标题：...
- 裁决：REJECT / SKIM_ONLY / DEEP_READ
- 记分卡：problem_clear=_ idea_nontrivial=_ baseline_fair=_ extensible=_  总分=_/4
- 一句话理由：...
- 关键记忆点（如有）：...
```

---
---

# Paper Triage (20-Minute Kill-or-Read)

> Core rule: A paper truly worth deep-reading will make you think "I have an idea" within 10-15 minutes. If that impulse never comes, move on without regret.

The user provides a paper (PDF, URL, or pasted text). Your job is to execute five strictly time-boxed phases and deliver a final forced verdict: **REJECT / SKIM_ONLY / DEEP_READ**. No hedging. No "maybe later."

---

## Phase 1: Three-Minute Death Gate (0-3 min)

**Read exactly two things: the Abstract and Figure 1 (or Table 1).**

Checklist:
- Can you state the research problem in one sentence?
- Does Figure 1 convey the core idea?
- Is this relevant to your current research direction?

**Elimination rate: 50%.** If after reading the abstract you still cannot articulate what problem this paper solves, or you simply do not care about the problem -- issue an immediate REJECT. Do not proceed.

---

## Phase 2: Introduction Attack (3-8 min)

Skim the Introduction with an adversarial mindset. Hunt for:
- The claimed contributions (usually numbered at the end of the intro)
- Differentiation from prior work -- genuine novelty or cosmetic repackaging?
- Is the motivation sound, or does it smell like "shoot the arrow, then paint the target"?

If the contributions are vague, the motivation is shaky, or you can instantly think of a simpler approach that achieves the same result -- downgrade toward SKIM_ONLY.

---

## Phase 3: Method Scan (8-13 min)

**Do NOT read equations line by line.** Focus on:
- The overall pipeline diagram or pseudocode
- Key assumptions (often buried in footnotes or appendices) -- are they reasonable?
- Computational complexity -- is this method practically usable?
- Relationship to methods you already know: combination, refinement, or genuinely new?

Award bonus points for any of the following:
- You spot a trick you can directly reuse in your own work
- The framework has obvious room for extension
- The theoretical analysis is clean and tight

---

## Phase 4: Experiment Audit (13-18 min)

Read experiments with a skeptical eye:
- Are baselines fair? Did they deliberately pick weak comparisons?
- Are datasets standard and sufficiently diverse?
- Are ablation studies thorough? Is every component validated?
- Are improvements statistically significant or within noise?
- Did they conveniently omit an important competing method?

**Red line:** If baselines are clearly unfair or key ablations are missing, penalize hard.

---

## Phase 5: Forced Verdict (18-20 min)

Time is up. Fill out the scorecard and issue your final verdict. "Undecided" is not an option.

### Quick Scorecard

| Dimension | Criterion | Score (0/1) |
|-----------|-----------|-------------|
| problem_clear | Problem is well-defined; you can state it in one sentence | |
| idea_nontrivial | The idea is non-trivial; not a naive combination of existing methods | |
| baseline_fair | Experiments use fair baselines with adequate comparisons | |
| extensible | The method has room for extension and can inspire follow-up work | |

**Verdict rules:**
- Total >= 3 --> **DEEP_READ** (schedule a thorough reading session)
- Total = 2 --> **SKIM_ONLY** (note key points, do not invest further)
- Total <= 1 --> **REJECT** (discard; do not look back)

---

## Structured Output

After completing triage, emit the following structured block for downstream consumption:

```
## Triage Verdict
- Title: ...
- Verdict: REJECT / SKIM_ONLY / DEEP_READ
- Scorecard: problem_clear=_ idea_nontrivial=_ baseline_fair=_ extensible=_  total=_/4
- One-line rationale: ...
- Key takeaway (if any): ...
```

---

## Pipeline Hint

If the verdict is **DEEP_READ**, suggest the user invoke `/extract` on this paper next to pull structured claims, methods, and results for deeper analysis.
