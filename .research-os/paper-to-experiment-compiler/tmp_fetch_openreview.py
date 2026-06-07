#!/usr/bin/env python3
"""Fetch OpenReview metadata for new candidate IDs (2026-06-04)."""
import requests, json
from pathlib import Path

# New candidates from today's search (not yet registered)
NEW_IDS = [
    # === line 1 benchmarks ===
    '2H03gm4Rq6',     # Towards Self-Evolving Agent Benchmarks: Validatable
    'HuxsI5Ecao',     # Can AI Agents Replicate Astrophysics Research Papers?
    'eY9RXNbIwr',     # Evaluating Language Model Agents on Real-World AI...
    'vUaY1t64ZZ',     # The Missing Infrastructure for AI Agent Evaluation
    '03z2bu1ruW',     # A Contextual Authorization Benchmark for LLM Agents
    'aUSUvS4dPL',     # A CTF-based Benchmark for LLM Agent Evaluation
    # === line 2 autonomous science ===
    'APjCXYORXO',     # An LLM-Agent Framework Towards Autonomous Data...
    'h6BT8RhrNc',     # A Benchmark for Automatic ML Research Agents
    'AEgyitdRWf',     # ML-Agent: Reinforcing LLM Agents for Autonomous...
    '8Ny1lp7vTq',     # A Self-driving Laboratory Optimizes A Scalable Process
    'UYEHUOSPmU',     # BAOSL: Benchmarking Active Optimization for Self-driving
    'PHkUNcno9n',     # BALSA: Benchmarking Active Learning Strategies for
    'L1jwyORby0',     # Hypothesis Hunting with Evolving Networks
    'ZAoUvoIyVq',     # Speak, Start, See, Sense: How NLP, Robotics, ...
    'k3523F7PpW',     # Search Strategies for Self-driving Laboratories
    # === line 3 infrastructure ===
    '3fIXW9mFfn',     # Reproducibility in medical image computing
    # === line 4 ontologies / spec ===
    'XPpHoJo4PT',     # Agent-Native Research Artifacts (key!)
    'eONq7FdiHa',     # Agent Harness Engineering: A Survey
    'cf92xtZK47',     # Agentic Continuous Evaluation of Skills (ACES)
    'nKB2TLYl0n',     # Data Models for Dataset Drift Controls
    'IOianP0UHC',     # A Pattern Language for Machine Learning Tasks
    'RwfrdKSgCE',     # Search, Exploration, and Generalization in MLE-bench
    # === line 5 case studies ===
    '0JtNyaHbNx',     # RoboCerebra
    'LZh48DTg71',     # Evaluating Real-World Robot Manipulation Policies
    'MtdrOCLAGY',     # TCD-Arena: Assessing Robustness of Time Series Causal
    '3k5CUGDLNdd',    # Benchmarking Offline Reinforcement Learning on Real
    'fHLtSxDFKC',     # Genie Envisioner
]

def val(x):
    if isinstance(x, dict) and 'value' in x: return x['value']
    return x

out = []
for i in NEW_IDS:
    rec = {'id': i, 'forum_url': f'https://openreview.net/forum?id={i}'}
    try:
        r = requests.get(f'https://api2.openreview.net/notes?id={i}', timeout=12)
        if r.status_code != 200 or not r.json().get('notes'):
            r = requests.get(f'https://api.openreview.net/notes?id={i}', timeout=12)
        rec['status'] = r.status_code
        data = r.json()
        notes = data.get('notes') or []
        if notes:
            n = notes[0]; c = n.get('content', {})
            for k in ['title','authors','abstract','TLDR','venue','venueid','track','keywords','pdf','code','supplementary_material']:
                if k in c: rec[k] = val(c[k])
            rec['invitations'] = n.get('invitations')
            rec['cdate'] = n.get('cdate'); rec['mdate'] = n.get('mdate')
    except Exception as e:
        rec['error'] = str(e)
    out.append(rec)

Path('.research-os/paper-to-experiment-compiler/searches/openreview_meta_20260604.json').write_text(
    json.dumps(out, ensure_ascii=False, indent=2), encoding='utf-8'
)
for rec in out:
    print('\n###', rec.get('title'), '|', rec.get('id'))
    print('venue:', rec.get('venue') or rec.get('venueid') or rec.get('track'))
    print('tldr:', (rec.get('TLDR') or '')[:200])
    print('abstract:', (rec.get('abstract') or '')[:600].replace('\n',' '))
    print('code:', rec.get('code'))
