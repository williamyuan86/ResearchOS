# ResearchOS

**AI-Powered Academic Research Pipeline** | **AI 驱动的科研全流程技能套件**

> 1 orchestrator + 16 composable skills covering the full research lifecycle — from literature mining to rebuttal writing.

ResearchOS is a set of prompt-based skills that turn any LLM (Claude, GPT, etc.) into a structured research assistant. It covers **5 stages** of the academic workflow through **17 skills** that can work standalone or be orchestrated as an automated pipeline.

ResearchOS 是一套基于提示词的技能集，可将任何 LLM 转化为结构化的科研助手。通过 **17 个技能**覆盖学术工作流的 **5 个阶段**，既可独立使用，也可通过编排器串联为自动化流水线。

---

## Pipeline Overview

```
Stage 1                   Stage 2              Stage 3
Literature Mining         Knowledge Engine     Idea Formation
┌────────────┐           ┌───────────────┐    ┌──────────────┐
│  paper-    │  paper-   │ knowledge-    │    │ idea-        │   topic-
│  discovery │→ triage →│ graph-builder │→  │ generator    │→ assessor
│            │  paper-   │ research-gap- │    │ (6D search   │   (8 survival
│ (3-source  │  deep-    │ finder        │    │  + 5 triggers│    checks)
│  harvest)  │  analysis │ (3 strategies)│    │  + dedup)    │
└────────────┘           └───────────────┘    └──────────────┘
      ↑                                             ↓
      │              Topic Selection Loop      ★ CHECKPOINT 1
      └──────────────── (max 3 iters) ─────────────┘
                                                    ↓
Stage 4                              Stage 5
Experiment System                    Paper Production
┌──────────────────┐    ┌────────┐  ┌───────────┐  ┌──────────┐  ┌─────────┐
│ experiment-      │    │ paper- │→ │ reference-│→ │ paper-   │→ │reviewer-│
│ planner          │    │ writer │  │ checker   │  │ refiner  │  │simulator│
│ (reviewer-       │    │        │  │ (7 DBs)   │  │ (top-    │  │(8+1 dim │
│  preemptive)     │    │        │  │           │  │  venue)  │  │ attack) │
└──────────────────┘    └────────┘  └───────────┘  └──────────┘  └─────────┘
   ★ CHECKPOINT 2       ★ CHECKPOINT 3                            ★ CP 4
                                                                     ↓
                                                              ┌───────────┐
                                                              │ rebuttal- │
                                                              │ writer    │
                                                              └───────────┘
```

**4 Human Checkpoints** ensure you stay in control at every critical decision point.

---

## Features

- **Human-in-the-Loop**: AI assists, humans decide. Checkpoints at topic selection, experiment approval, draft review, and submission
- **Tool-Agnostic**: Pure prompt engineering — works with any LLM platform that supports markdown
- **Pipeline-Compatible**: Standardized input/output formats enable skill chaining
- **Bilingual**: Full Chinese/English support across all skills
- **Innovation Augmentation**: Expands your search space across 6 dimensions with 5 innovation trigger sources, while filtering out already-published ideas

---

## Skill Inventory

| # | Skill | Stage | What it does |
|---|-------|-------|-------------|
| 0 | **research-os** | Orchestrator | State-machine pipeline manager with 16 states, 4 checkpoints, auto mode |
| 1 | **paper-discovery** | Literature Mining | 3-source paper harvesting: online search + local PDFs + citation chains |
| 2 | **paper-triage** | Literature Mining | 20-min kill-or-read decision |
| 3 | **paper-deep-analysis** | Literature Mining | 5-layer progressive extraction, competitive intelligence |
| 4 | **knowledge-graph-builder** | Knowledge Engine | Entity-relation graph from papers (Problem, Method, Dataset, Metric) |
| 5 | **research-gap-finder** | Knowledge Engine | 3 strategies: gap detection, assumption relaxation, method grafting |
| 6 | **idea-generator** | Idea Formation | 6D idea space + 5 trigger sources + published-idea deduplication |
| 7 | **topic-assessor** | Idea Formation | PhD topic viability: 8 survival checks |
| 8 | **experiment-planner** | Experiment System | Reviewer-preemptive design: baselines, datasets, metrics, ablations |
| 9 | **paper-writer** | Paper Production | End-to-end manuscript drafting |
| 10 | **reference-checker** | Paper Production | 7-database cross-verification to catch hallucinated citations |
| 11 | **paper-refiner** | Paper Production | Top-venue academic writing polish |
| 12 | **reviewer-simulator** | Paper Production | Adversarial review simulation (8+1 attack dimensions) |
| 13 | **rebuttal-writer** | Paper Production | Structured rebuttal with per-comment-type strategies |
| 14 | **deep-researcher** | General | Rigorous research with APA 7 citations and 3 user checkpoints |
| 15 | **experiment-pivot-audit** | Experiment System | Turns flat/noisy domain experiments into publishable evidence: split-leakage audit, ablation-gap decomposition, proxy-vs-estimand diagnosis, semi-synthetic planted-mechanism benchmarks |
| 16 | **paper-polish-overleaf** | Paper Production | End-to-end polish + Overleaf release: buried selling points, self-defeating prose, Fig. 1/Fig. 2 design, `.bib` audit, package overflow and font-metric checks |

---

## Data Sources

Paper Discovery searches across:

| Source | Type |
|--------|------|
| **arXiv** | Preprints |
| **OpenReview** | Peer review (ICLR, NeurIPS) |
| **Semantic Scholar** | Semantic search + citation graph |
| **Papers with Code** | Paper-code-benchmark linking |
| **Google Scholar** | Broadest academic coverage |
| **DBLP** | CS bibliography |
| **Local PDFs** | Your own papers |

Reference Checker cross-verifies against 7 databases.

---

## Installation

### OpenClaw

Copy the skills to your OpenClaw skills directory:

```bash
git clone https://github.com/<your-username>/ResearchOS.git
cp -r ResearchOS/skills/*-1.0.0 ~/.openclaw/skills/
```

> **Note**: If you install `research-os-1.0.0` (the orchestrator), install all 16 sub-skills — the pipeline needs them.

### Claude Code

```bash
git clone https://github.com/<your-username>/ResearchOS.git
cp -r ResearchOS/claude_skills/* ~/.claude/skills/
```

### Other Platforms

All skills are pure markdown prompts. Copy the `SKILL.md` content into your platform's system prompt or custom instruction field.

---

## Quick Start

### Standalone usage (any single skill)

```
/paper-discovery "transformer attention mechanisms in NLP"
```

### Full pipeline (via orchestrator)

```
/research-os start my-project
/research-os status
/research-os next
```

The orchestrator will guide you through all 5 stages with checkpoints.

---

## Project Structure

```
ResearchOS/
├── README.md
├── LICENSE
├── skills/                          # OpenClaw format (with version suffix)
│   ├── research-os-1.0.0/
│   │   ├── SKILL.md
│   │   └── _meta.json
│   ├── paper-discovery-1.0.0/
│   ├── paper-triage-1.0.0/
│   ├── paper-deep-analysis-1.0.0/
│   ├── knowledge-graph-builder-1.0.0/
│   ├── research-gap-finder-1.0.0/
│   ├── idea-generator-1.0.0/
│   ├── topic-assessor-1.0.0/
│   ├── experiment-planner-1.0.0/
│   ├── paper-writer-1.0.0/
│   ├── reference-checker-1.0.0/
│   ├── paper-refiner-1.0.0/
│   ├── reviewer-simulator-1.0.0/
│   ├── rebuttal-writer-1.0.0/
│   ├── deep-researcher-1.0.0/
│   ├── experiment-pivot-audit-1.0.0/
│   └── paper-polish-overleaf-1.0.0/
└── claude_skills/                   # Claude Code format (no version suffix)
    ├── research-os/
    ├── paper-discovery/
    ├── ...
    ├── deep-researcher/
    ├── experiment-pivot-audit/
    └── paper-polish-overleaf/
```

---

## Design Philosophy

ResearchOS draws from the **Innovation Space Map** framework:

1. **6-Dimensional Idea Space**: Problem, Method, Knowledge Transfer, Efficiency, Reliability, Scaling
2. **5 Innovation Trigger Sources**: Pain points, cross-domain analogies, assumption challenges, efficiency bottlenecks, failed experiments
3. **Innovation Mechanism Graph**: Systematic mapping of how breakthroughs emerge from combinations and recombinations

The key principle: **AI expands the search space, humans make the creative decisions.**

---

## Contributing

Contributions are welcome! Each skill is a self-contained markdown file, making it easy to:

- Improve existing skill prompts
- Add new skills following the pipeline convention
- Port skills to new platforms
- Translate to additional languages

---

## License

[MIT](LICENSE)

---

## Acknowledgments

Built with prompt engineering principles from the OpenClaw and Claude Code ecosystems.
