#!/usr/bin/env python3
"""Identify top triage candidates from today's discovery and write the daily report."""
import json, os
from datetime import datetime

RESULTS_DIR = "/home/wyuan/.openclaw/workspace/.research-os/ego-exo-self-coached-vla/searches"
DAILY_DIR = "/home/wyuan/.openclaw/workspace/.research-os/ego-exo-self-coached-vla/daily"

with open(f"{RESULTS_DIR}/targeted_search_20260521.json") as f:
    data = json.load(f)

# Score papers for relevance to our project
scored = []
for p in data['papers']:
    score = 0
    t = p['title'].lower()
    a = p['abstract_snippet'].lower()
    combined = t + " " + a
    
    keywords_high = ['ego-exo', 'egocentric', 'exocentric', 'first-person', 'third-person',
                     'cross-view', 'cross view', 'ego exo', 'instructional video']
    keywords_med = ['robot', 'manipulation', 'vla', 'vlm', 'reward', 'critique', 
                    'skill', 'imitation', 'hindsight', 'self-improve', 'self-correct',
                    'progress', 'policy', 'reinforcement']
    
    for kw in keywords_high:
        if kw in combined:
            score += 3
    for kw in keywords_med:
        if kw in combined:
            score += 1
    
    # Bonus for recent papers (2025-2026)
    year = p['published'][:4] if len(p['published']) >= 4 else "2020"
    if year in ['2026', '2025']:
        score += 0.5
    
    scored.append((score, p))

scored.sort(key=lambda x: -x[0])

# Get top candidates
high_priority = [p for s, p in scored if s >= 2]
medium_priority = [p for s, p in scored if 1 <= s < 2]

# Write daily report
today = datetime.now().strftime("%Y-%m-%d")
report = f"""# Ego-Exo Self-Coached VLA — Daily Cron Report: {today}

## Summary
Second daily paper-discovery run. Conducted 10 targeted arXiv searches in cs.RO / cs.CV / cs.AI categories. Found 69 unique papers, of which 68 were new to the registry. Identified {len(high_priority)} high-priority candidates for triage.

## Search Execution
- **10 queries** across cs.RO (robotics), cs.CV (computer vision), cs.AI categories
- Previous constraint: arXiv-only (Brave Search API still not configured)
- Improvement over yesterday: **category-filtered queries** drastically reduced false positives

## New Papers Discovered — High Priority for Triage
### Tier 1: Directly Relevant ({len(high_priority)} papers)
"""
for p in high_priority:
    authors = ', '.join(p['authors'][:3])
    report += f"""- **[{p['arxiv_id']}]** ({p['published']}) *{p['title'][:120]}*
    - Authors: {authors} | Category: {p['category']}
    - Snippet: {p['abstract_snippet'][:200]}
"""

report += f"""
### Tier 2: Potentially Relevant ({len(medium_priority)} papers)
"""
for p in medium_priority:
    authors = ', '.join(p['authors'][:2])
    report += f"- **[{p['arxiv_id']}]** ({p['published']}) *{p['title'][:100]}* — {authors}\n"

# Key findings analysis
report += """
## Key Findings & Analysis

### Most Relevant to Our Approach

1. **ProcVLM** ([2605.08774]) — Procedure-Grounded Progress Rewards for Robotic Manipulation
   - Directly relevant to our Ego Execution Critic: learns progress rewards grounded in procedure steps
   - Could serve as baseline for our Schema-grounded reward design

2. **EgoExo-Gen** ([2504.11732]) — Ego-centric Video Prediction by Watching Exo-centric Videos
   - Ego-centric video generation from exo-centric input; complementary to our exo→schema pipeline

3. **Exo2Ego** ([2503.09143]) — Exocentric Knowledge Guided MLLM for Egocentric Video Understanding
   - Direct cross-view knowledge transfer framework; very close to our Exo-to-Schema module

4. **Look and Tell** ([2510.22672]) — Multimodal Grounding Across Egocentric and Exocentric Views
   - New dataset for ego-exo cross-view grounding evaluation

5. **RoboEvolve** ([2605.13775]) — Co-Evolving Planner-Simulator for Robotic Manipulation
   - Self-improvement loop approach, complementary to our Critique-conditioned framework

6. **Generalizable Dense Reward** ([2604.00055]) — Dense Reward for Long-Horizon Tasks
   - Relevant to our progress score design in Schema-grounded Ego Critic

7. **IntentVLA** ([2605.14712]) — Short-Horizon Intent Modeling for Aliased Robot Manipulation
   - VLA architecture relevant for our downstream training experiments

### Papers Already Known
- **RoboAlign-R1** ([2605.03821]) — already discovered in yesterday's run
- **Generating 6DoF Trajectories from Egocentric** ([2506.03605]) — already discovered

## Pipeline State
- Current phase: **1.1 (DISCOVERY)** — continuing
- Searches executed this run: **10** (arXiv category-targeted)
- Papers identified this run: **69** (68 new to registry)
- High-priority triage candidates: **{len(high_priority)}** ready for paper-triage
- Paper registry total: ~167 papers (project-related + prior projects)
- Next step: paper-triage on high-priority candidates

## Issues / Blockers
- **Brave Search API not configured** — still limited to arXiv-only coverage
- Semantic Scholar / web search unavailable without API key
- Category-filtered arXiv search helps but misses papers in non-standard categories
- Can't run paper-triage automatically without skill invocation infrastructure

## Triage-Ready Candidates
The following {len(high_priority)} papers should be triaged next:
"""
for i, p in enumerate(high_priority[:10]):
    report += f"{i+1}. [{p['arxiv_id']}] {p['title'][:90]}\n"

# Save report
os.makedirs(DAILY_DIR, exist_ok=True)
report_path = f"{DAILY_DIR}/{today}-cron.md"
with open(report_path, 'w') as f:
    f.write(report)

print(f"Report saved to: {report_path}")
print(f"High-priority: {len(high_priority)}, Medium-priority: {len(medium_priority)}")
