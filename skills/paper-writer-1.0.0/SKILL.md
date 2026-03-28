---
name: paper-writer
description: >
  Merged skill combining research-paper-writer and academic-writing for
  end-to-end academic paper drafting. Produces publication-ready manuscripts
  with proper structure, citations, and scholarly writing style.
  Use when the user asks to write, draft, or outline a research paper.
version: 2.1.0
metadata:
  openclaw:
    emoji: "📝"
    pipeline_hint: "Part of Research OS manuscript pipeline. Can delegate file-aware drafting to Claude Code worker mode, then hand the draft to paper-refiner."
---

# Paper Writer

## Pipeline Context / 流水线上下文

Part of **Research OS**.
Receives research findings from `deep-researcher` or raw experiment results.
Outputs a complete paper draft.
Feeds into `reference-checker` then `paper-refiner`.

属于 **Research OS** 流水线。
从 `deep-researcher` 接收研究发现或原始实验结果，输出完整论文草稿，
随后交由 `reference-checker` 和 `paper-refiner` 进一步处理。

---

## Execution Backend / 执行后端

支持 `backend: direct` 和 `backend: claude-code`。
`claude-code` 推荐用于需要把草稿写入本地 manuscript 文件、section 文件或可继续精修的写作资产时。

共享 worker 契约：`../research-os-1.0.0/references/claude-code-worker-mode.md`
本 skill 的 worker 资产：`references/claude-code-worker-prompt.md`、`references/claude-code-output-schema.json`
共享 runner：`../research-os-1.0.0/scripts/run-claude-code-worker.sh`

---

## 1. Paper Structure Template / 论文结构模板

Every paper MUST include the following sections unless the user explicitly
requests otherwise:

```
1. Title
2. Abstract              (150-250 words, self-contained)
3. Introduction          (motivation → gap → contribution → results → outline)
4. Related Work          (thematic grouping, NOT chronological listing)
5. Methodology           (logical order; notation before usage; equations + intuition)
6. Experiments           (research questions → setup → results)
7. Results & Analysis    (data, explanation, ablation, error analysis)
8. Discussion            (implications, limitations, generalizability)
9. Conclusion            (summarize contributions, future work)
10. References
```

### Section-Specific Guidance / 各节细则

**Title** -- Concise, reflects the core contribution. Avoid unnecessary jargon.

**Abstract** -- Self-contained summary readable without the full paper.
- Sentence 1-2: broad context and motivation.
- Sentence 3-4: specific problem and gap.
- Middle: approach and methodology.
- End: key results and contributions.

**Introduction** -- Build from general to specific (inverted pyramid).
- Start with real-world motivation or compelling problem.
- Identify the research gap clearly.
- List main contributions (typically 3-5 bullet points).
- Summarize key results with numbers where possible.
- Close with a paper-organization paragraph (outline).

**Related Work** -- Group by theme or methodology, not chronologically.
- Compare explicitly: "Unlike [X] which focuses on Y, our approach..."
- Identify gaps: "However, these approaches do not address..."
- Position your work clearly relative to prior art.

**Methodology** -- Present in logical order.
- Introduce notation and definitions before using them.
- Pair every equation with intuitive explanation in prose.
- Justify design decisions and trade-offs.
- Include architecture diagrams or algorithm pseudocode when helpful.

**Experiments** -- Organize around research questions.
- State each research question (RQ) explicitly.
- Describe experimental setup: datasets, baselines, metrics, hardware.
- Present results question-by-question.

**Results & Analysis** -- Go beyond reporting numbers.
- Present data in tables and figures; describe trends objectively.
- Provide explanations for observed behavior.
- Include ablation studies to isolate contributions.
- Perform error analysis; acknowledge negative or unexpected results.

**Discussion** -- Broader perspective.
- Implications of results for the field.
- Limitations and threats to validity (be honest).
- Generalizability to other domains or settings.

**Conclusion** -- Crisp summary.
- Restate contributions in 2-3 sentences.
- Outline concrete future work directions.
- Do NOT introduce new information here.

**References** -- See citation standards below.

---

## 2. Non-Linear Writing Order (Critical!) / 非线性写作顺序（关键！）

Do NOT write the paper from top to bottom. Follow this order:

| Step | Section              | Rationale                                      |
|------|----------------------|-------------------------------------------------|
| 1    | **Methodology**      | Core contribution; everything else derives from it. |
| 2    | **Experiments & Results** | Validate the methodology; reveals what to highlight. |
| 3    | **Introduction**     | Now you know exactly what to motivate.          |
| 4    | **Related Work**     | Position against the contribution you just described. |
| 5    | **Abstract & Conclusion** | Written LAST; they summarize the final content. |

先写方法论（核心贡献），再写实验与结果，然后写引言，
接着写相关工作，最后写摘要和结论。

---

## 3. Citation Standards / 引用规范

### Allowed Sources / 允许的来源

- Peer-reviewed journal articles
- Conference proceedings (e.g., NeurIPS, ICML, ACL, CVPR, AAAI)
- Academic books and monographs
- Official technical reports and dissertations
- Preprints on arXiv (acceptable for recent work, note preprint status)

### Prohibited Sources / 禁止的来源

- Blog posts (Medium, personal blogs, etc.)
- CSDN, Stack Overflow, Wikipedia
- News articles (unless analyzing current events specifically)
- Unverified or non-academic web pages

### Format / 格式

- Use numbered references: `[1]`, `[2]`, etc.
- Numbers are assigned sequentially by order of first appearance.
- Place citations immediately after the relevant claim or at end of sentence.
- Multiple citations in one spot: `[3, 7, 12]`.
- Reference list at the end follows this pattern:

```
[1] A. Author, B. Author, and C. Author, "Title of paper," in Proc.
    Conference Name, Year, pp. 123-456.
[2] D. Author, "Title of journal article," Journal Name, vol. X,
    no. Y, pp. 123-456, Month Year.
[3] E. Author, Book Title, Edition. City: Publisher, Year.
```

- Minimum 15-20 references for a full paper.
- Mix recent work (last 5 years) with foundational references.
- Include DOI or URL when available.
- See `references/section-guide.md` for additional section conventions.

所有引用必须来自学术来源，禁止引用博客、CSDN、维基百科等非学术网页。
采用顺序编号 `[1]`, `[2]` 格式，详见 `references/section-guide.md`。

---

## 4. Writing Quality Rules / 写作质量规则

### Tone and Register / 语气与措辞

- Formal academic tone throughout; no colloquialisms.
- Third-person perspective preferred ("We propose..." is acceptable for
  author contributions; avoid "I").
- Precise technical terminology; avoid vague qualifiers ("very", "many",
  "significant") without supporting data.

### Tense Conventions / 时态规范

- **Present tense** for established facts and general truths:
  "Neural networks approximate complex functions."
- **Past tense** for describing specific prior studies:
  "Smith et al. [3] demonstrated that..."
- **Present tense** for your own methodology:
  "We define the loss function as..."
- **Past tense** for your own experimental procedures:
  "We trained the model for 100 epochs."

### Acronyms and Terminology / 缩写与术语

- Define every acronym on first use:
  "Conditional Independence (CI) tests are central to..."
- After definition, use the acronym consistently.
- Maintain a consistent terminology table if the paper introduces
  multiple new terms.

### Quantification / 量化表达

- Quantify all claims with specific metrics:
  BAD:  "Our method significantly outperforms the baseline."
  GOOD: "Our method achieves an F1 score of 0.87, a 12.3% improvement
         over the strongest baseline (0.775)."
- Report confidence intervals or standard deviations where applicable.
- Use appropriate statistical tests for significance claims.

### Language Matching / 语言匹配

- Respond in the same language the user uses.
- If the user writes in Chinese, draft the paper in Chinese
  (technical terms may remain in English where conventional).
- If the user writes in English, draft entirely in English.

用户使用中文提问时，论文用中文撰写（专业术语可保留英文）；
用户使用英文提问时，论文全部用英文撰写。

---

## 5. Workflow / 工作流程

### Step A: Clarify Scope / 明确范围

Before writing, confirm with the user:

1. What is the main research question or contribution?
2. Target venue or format (conference, journal, workshop)?
3. Desired length (page count or word count)?
4. Formatting standard (IEEE, ACM, or other)?
5. Available materials (data, figures, prior drafts)?

### Step B: Create Outline / 创建大纲

- Develop a detailed section-by-section outline.
- Identify where figures, tables, and algorithms are needed.
- Get user approval on the outline before proceeding.

### Step C: Draft Sections (Non-Linear Order) / 起草各节

Follow the non-linear writing order from Section 2 above.

### Step D: Add Citations / 添加引用

- Reference related work throughout the text.
- Support claims with evidence from the literature.
- Build a complete reference list.

### Step E: Self-Review / 自查

Before presenting the draft, verify:

- [ ] Logical flow between all sections.
- [ ] Terminology is consistent throughout.
- [ ] All figures and tables are referenced in the text.
- [ ] Abstract accurately reflects the final content.
- [ ] All citations are numbered sequentially and appear in the reference list.
- [ ] No prohibited sources in references.
- [ ] Acronyms defined on first use.

---

## 6. Human Checkpoint / 人工审查节点

> **IMPORTANT / 重要**:
> After producing the complete draft, mark it for **human review**.
> The author must review the full draft for factual accuracy, tone,
> and completeness before the paper proceeds to `paper-refiner`.
> Do NOT skip this step. Flag it explicitly in your output.

完成草稿后，必须标记为"待人工审查"。作者需审阅全文的事实准确性、
语气和完整性，审查通过后方可交由 `paper-refiner` 进行精修。

---

## 7. Output Format / 输出格式

Wrap the main paper content within `<ama-doc></ama-doc>` tags to
distinguish the core manuscript from conversational remarks.

Use Markdown for all formatting. Structure with proper heading levels:
`#` for the title, `##` for major sections, `###` for subsections.

---

## 8. Important Reminders / 重要提醒

- **Never fabricate data, evidence, or citations.** All references must be
  real and verifiable.  切勿伪造数据、证据或引用。
- **Quality over speed.** Take time to structure properly and write clearly.
  质量优先于速度。
- **Be honest about limitations.** Acknowledge gaps or constraints.
  诚实面对局限性。
- **User provides the research content.** This skill structures, organizes,
  and writes; the user supplies the technical contributions and findings.
  用户提供研究内容，本技能负责组织和撰写。

---

## Claude Code Delegation Contract / Claude Code 交接契约

```yaml
model_used:
  provider: "<anthropic | openai | google | local | none>"
  name: "<exact model id or none>"
  execution_path: "<claude-code | direct | local_llm | tool_only>"
manuscript_bundle:
  output_root: "<manuscript root>"
  draft_files:
    - path: "<path to draft file>"
      role: "<main-manuscript | section-draft | appendix>"
      description: "<what this file contains>"

delegation_request:
  enabled: <true | false>
  target: "<none | claude-code>"
  task_type: "<outline-expansion | section-draft | full-manuscript-draft>"
  prompt_template: "references/claude-code-worker-prompt.md"
  output_schema: "references/claude-code-output-schema.json"
  output_path: "<artifact path>"
  workdir: "<absolute path>"
  writable_roots:
    - "<absolute path>"

delegation_result:
  backend: "<none | claude-code>"
  status: "<not_run | success | partial | failed>"
  summary: "<one-line result summary>"
  output_path: "<artifact path>"
  writes_performed:
    - "<path>"
```
