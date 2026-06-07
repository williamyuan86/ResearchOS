#!/usr/bin/env python3
"""Fetch OpenReview metadata for new candidate IDs (2026-06-05).
Prioritized by likely relevance to Paper-to-Experiment Compiler.
"""
import requests, json, time
from pathlib import Path

# Prioritized new IDs (filtered from today's searches, excluding ones already in yesterday's list)
PRIORITY_IDS = [
    # === TIER 1: STRONG (likely DEEP_READ) ===
    # Line 1: re-benchmarks / paper-to-code
    'io6WvPqANh',     # Benchmarking LLM Agents on Replicability Studies
    '3DcaUTjdKc',     # Paper2Code: Automating Code Generation from Scientific Papers
    'HjNcRwIwdg',     # HiRAS: A Hierarchical Multi-Agent Framework for Paper-to-Code
    # Line 2: ML research / autonomous
    'ryTr83DxRq',     # MLGym: A New Framework and Benchmark
    'N9wD4RFWY0',     # Benchmarking LLMs as AI Research Agents
    '8gdfWRilR7',     # TimeSeriesGym: A Scalable Benchmark
    'zGr73fcSsB',     # HARPA: A Testability-Driven, Literature-Grounded
    'cZFgsLq8Gs',     # DeepScientist
    # Line 4: executable protocol / spec / verification (kernel language)
    '6CBLcRkuaN',     # From Natural Language to Executable Pipelines
    '2BMCdwI0m1',     # From Ambiguous Feedback to Verifiable Repair via Formal
    '5BRMteyNOp',     # Unleashing Scientific Reasoning for Bio-experimental
    'INX9FhqbUM',     # MermaidFlow-CF: How Agentic Workflow Representation
    'QuaJ6kJaBm',     # Flash-Searcher: Fast and Effective Web Agents via DAG
    'wi7ErtsbwL',     # Executable Governance for AI: Translating Policies
    # Line 5: case studies
    's0nYSwlV3I',     # Causal Discovery from Temporal Data with Long-term
    'T29Oa85nzw',     # CausalProfiler: Generating Synthetic Benchmarks
    'Z1TMV4bGuu',     # Rethinking Multimodal Time-Series Forecasting Evaluation
    'CsoR8ztROC',     # TimeRecipe: A Time-Series Forecasting Recipe
    'a7Qa4CcHak',     # Terminal-Bench: Benchmarking Agents on Hard, Realistic
    'YGPQP4LElE',     # Provenance Networks: End-to-End Exemplar-Based Explainability
    'oGbzk8xuVT',     # BuilderBench -- A benchmark for generalist agents
    # === TIER 2: MEDIUM (likely SKIM_ONLY) ===
    '1czvoaleI3',     # AutoReproduce: Automatic AI Experiment Reproduction with Paper Lineage (competitor re-emergence)
    '5ecSiEzBUm',     # Idea2Plan
    '2CHz6NYBmd',     # Helix: Evolutionary RL for Open-ended
    'lfsjVdi72l',     # SEED-SET: Scalable Evolving Experimental Design
    'fHsVNklKOc',     # User-aware Agent Evaluation with Automated Error Analysis
    'ndHE6IfOnw',     # Discovering Architectures via an Evolutionary Agentic
    'AJMgU3Rspx',     # SpeechQC-Agent: A Natural Language Driven Multi-Agent
    'EtzJy9yI5J',     # DAComp: Benchmarking Data Agents
    'sZIkXA6pMh',     # LLM-REVal: Can We Trust LLM Reviewers Yet?
    'tQJYKwc3n4',     # RoboCasa365
    'nESyz4PvJL',     # VLMgineer
    'EOoinHRJ0P',     # IMPERMANENT: A Live Benchmark for Temporal Generalization
    'Vjruxvp1Xd',     # Agent-X
    'eMuJZXwAn1',     # WebArena-Pro
    'nPvEFTxoHw',     # VizAgentBench
    'r6p9eaJP5d',     # STAR: Next-Scaled Autoregressive Model for Time Series
    '4bnCXOtHTm',     # Learning Dynamic Causal Graphs Under Parametric
]

def val(x):
    if isinstance(x, dict) and 'value' in x: return x['value']
    return x

out = []
for i in PRIORITY_IDS:
    rec = {'id': i, 'forum_url': f'https://openreview.net/forum?id={i}'}
    try:
        r = requests.get(f'https://api2.openreview.net/notes?id={i}', timeout=12)
        if r.status_code != 200 or not r.json().get('notes'):
            time.sleep(0.5)
            r = requests.get(f'https://api.openreview.net/notes?id={i}', timeout=12)
        rec['status'] = r.status_code
        data = r.json()
        notes = data.get('notes') or []
        if notes:
            n = notes[0]; c = n.get('content', {})
            for k in ['title','authors','abstract','TLDR','venue','venueid','track','keywords','pdf','code','supplementary_material']:
                if k in c: rec[k] = val(c[k])
            rec['invitations'] = n.get('invitations')
            rec['cdate'] = n.get('cdate')
            rec['mdate'] = n.get('mdate')
        out.append(rec)
        time.sleep(0.4)
    except Exception as e:
        rec['error'] = str(e)
        out.append(rec)

out_path = Path('.research-os/paper-to-experiment-compiler/searches/openreview_meta_20260605.json')
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf-8')
print(out_path)
print(json.dumps({'total': len(out), 'fetched': sum(1 for r in out if r.get('title')), 'errors': sum(1 for r in out if r.get('error'))}, ensure_ascii=False))
