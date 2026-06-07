#!/usr/bin/env python3
"""Daily browser-based venue-first search for paper-to-experiment-compiler.
Generated for 2026-06-06 (Saturday).

Uses DuckDuckGo via web-pilot google_search.py (Google is rate-limited / blocked
for the current browser session). DDG returns clean SERP for site: queries.

Strategy vs 2026-06-05:
- Re-emphasize ARA (Agent-Native Research Artifacts) as the highest-threat work
- Track direct competitor AutoReproduce (1czvoaleI3) for any revision/withdraw
- Add CVPR 2026 / ICML 2026 / NeurIPS 2026 / KDD 2026 site queries
- Add typed-protocol / executable-DAG / failure-diagnosis-ontology queries
- Add MLReplicate / PRBench / ReplicationBench follow-ups
- Add per-line coverage of at least 2 venue categories
- Add specific case-study queries (physics, astrophysics, robotics, TSF, causal)
"""
import json, sys, subprocess
from pathlib import Path

QUERIES = [
  # === line 1: benchmarks/evals — KDD 2026 D&B, ICML 2026 final, NeurIPS 2026 D&B ===
  ("line1_benchmarks", "openreview", "site:openreview.net KDD 2026 Datasets Benchmarks Track"),
  ("line1_benchmarks", "openreview_forum", "site:openreview.net/forum?id= paper reproduction benchmark agent 2026"),
  ("line1_benchmarks", "proceedings", "site:proceedings.mlr.press research agent experiment evaluation 2026"),
  ("line1_benchmarks", "neurips", "site:papers.nips.cc AI research agent experiment evaluation 2025"),
  ("line1_benchmarks", "openreview_forum", "site:openreview.net/forum?id= AutoReproduce paper lineage reproduction"),
  ("line1_benchmarks", "openaccess", "site:openaccess.thecvf.com ICML 2026 paper reproduction benchmark"),
  # === line 2: autonomous science — AI-Researcher, ScienceBoard, R&D-Agent, CycleResearcher, HARPA, DeepScientist ===
  ("line2_autonomous_science", "openreview", "site:openreview.net scientific discovery agent LLM 2026 oral spotlight"),
  ("line2_autonomous_science", "openreview_forum", "site:openreview.net/forum?id= autonomous experimentation hypothesis generation 2026"),
  ("line2_autonomous_science", "proceedings", "site:proceedings.mlr.press AI scientist autonomous end-to-end research 2026"),
  ("line2_autonomous_science", "openreview_forum", "site:openreview.net/forum?id= DeepScientist scientific discovery 2026"),
  # === line 3: reproducibility infrastructure — RO-Crate, ARA, experiment tracking ===
  ("line3_infrastructure", "openreview", "site:openreview.net RO-Crate research object computational reproducibility 2026"),
  ("line3_infrastructure", "openreview_forum", "site:openreview.net/forum?id= experiment tracking provenance machine learning 2026"),
  ("line3_infrastructure", "openreview_forum", "site:openreview.net/forum?id= Agent-Native Research Artifacts XPpHoJo4PT"),
  ("line3_infrastructure", "neurips", "site:papers.nips.cc experiment reproducibility infrastructure benchmark 2025"),
  # === line 4: ontologies / typed executable / failure diagnosis — kernel's core ===
  ("line4_ontologies", "openreview", "site:openreview.net typed executable protocol experiment specification"),
  ("line4_ontologies", "openreview_forum", "site:openreview.net/forum?id= failure diagnosis ontology machine learning agent"),
  ("line4_ontologies", "proceedings", "site:proceedings.mlr.press structured experiment specification machine learning"),
  ("line4_ontologies", "openreview_forum", "site:openreview.net/forum?id= executable DAG experiment pipeline agent"),
  # === line 5: case studies — robot / causal / time series / vision reproduction 2026 ===
  ("line5_case_studies", "openreview", "site:openreview.net robot learning benchmark reproducible 2026 ICLR oral"),
  ("line5_case_studies", "openreview_forum", "site:openreview.net/forum?id= causal discovery benchmark ICML NeurIPS 2026"),
  ("line5_case_studies", "robotics", "site:roboticsconference.org CoRL 2026 paper benchmark reproducible learning"),
  ("line5_case_studies", "openreview", "site:openreview.net time series forecasting benchmark evaluation 2026"),
  ("line5_case_studies", "openreview", "site:openreview.net vision benchmark reproducibility agent 2026"),
]

def run_query(query, engine='duckduckgo'):
    """Run a single query via web-pilot google_search.py"""
    cmd = ['python3', 'skills/web-pilot/scripts/google_search.py', query, '--engine', engine]
    try:
        out = subprocess.check_output(cmd, timeout=60, text=True)
        return json.loads(out)
    except subprocess.CalledProcessError as e:
        return {'_error': f'CalledProcessError: rc={e.returncode}', '_stderr': e.output[:500]}
    except subprocess.TimeoutExpired:
        return {'_error': 'TimeoutExpired 60s'}
    except json.JSONDecodeError as e:
        return {'_error': f'JSONDecodeError: {e}', '_raw': (out if 'out' in dir() else '')[:500]}

def main():
    results = []
    for i, (line, qtype, query) in enumerate(QUERIES, 1):
        print(f'[{i:2d}/{len(QUERIES)}] L:{line[:12]:12s} | {query[:75]}', flush=True)
        r = run_query(query, engine='duckduckgo')
        if isinstance(r, list):
            results.append({
                'line': line,
                'query_type': qtype,
                'query': query,
                'engine': 'duckduckgo',
                'blocked': False,
                'result_count': len(r),
                'results': r[:10]
            })
            print(f'         -> {len(r)} items', flush=True)
        else:
            results.append({
                'line': line,
                'query_type': qtype,
                'query': query,
                'engine': 'duckduckgo',
                'blocked': True,
                'error': r.get('_error', 'unknown'),
                'result_count': 0,
                'results': []
            })
            print(f'         -> ERR: {r.get("_error","")[:80]}', flush=True)
    out = Path('.research-os/paper-to-experiment-compiler/searches/search_20260606_browser_google.json')
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({
        'generated_at': '2026-06-06T23:42:00+08:00',
        'engine': 'duckduckgo_via_webpilot',
        'note': 'Google was rate-limited/blocked; switched to DuckDuckGo which gave clean site: results for OpenReview / NeurIPS / PMLR / Robotics / CVF',
        'queries': results
    }, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'\nWROTE: {out}')
    print(json.dumps({
        'queries': len(results),
        'nonempty': sum(1 for r in results if r.get('result_count', 0) > 0),
        'blocked': sum(1 for r in results if r.get('blocked')),
        'errors': sum(1 for r in results if r.get('error'))
    }, ensure_ascii=False))

if __name__ == '__main__':
    main()
