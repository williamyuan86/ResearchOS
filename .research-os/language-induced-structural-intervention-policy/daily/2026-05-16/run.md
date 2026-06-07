# Daily Discovery Run — 2026-05-16

## Execution Summary
- **Status**: 0 new papers (all candidates already registered)
- **Network conditions**: Brave API unavailable, SearXNG blocked, arXiv accessible via HTTP proxy
- **Search routes executed**: arXiv Atom API (causal confusion IL, structural intervention robot, language-attention-causal-robot交叉查询)
- **Cumulative (post-run)**: 3 DEEP_READ / 42 SKIM_ONLY / 4 REJECT = 46 papers

## Candidate Review
All arXiv IDs retrieved this run were checked against pipeline-state.json paper registry:
- 2605.12090 → SKIM_ONLY (World Action Models) — registered 2026-05-15
- 2604.18000 → SKIM_ONLY (BeTTER) — registered 2026-05-15
- 2604.03613 → SKIM_ONLY (Human-Robot Copilot) — registered 2026-05-15
- 2603.11811 → SKIM_ONLY (RADAR) — registered 2026-05-15
- 2603.03278 → SKIM_ONLY (Tether) — registered 2026-05-15
- 2603.01113 → SKIM_ONLY (From Dialogue to Execution) — registered 2026-05-15

## Level 1 Competitor Audit
All 5 Level 1 competitors confirmed catalogued:
- GuidedVLA (2605.12369, RSS 2026) — action attention head specialization, manual auxiliary signals
- CIVIL (2504.17959) — language→saliency mask, mask≠structural variable
- AutoFocus-IL (2511.18617) — VLM→saliency supervision, no LanguageCausalGraph
- OREO (2110.14118, NeurIPS 2021) — object dropout, no edge-level semantics
- CAGE (2410.14974) — temporal causal attention, non-language-induced

## Output Files
- Daily report: `daily-reports/2026-05-16.md`
- pipeline-state.json: updated (decision_log + daily_runs appended)