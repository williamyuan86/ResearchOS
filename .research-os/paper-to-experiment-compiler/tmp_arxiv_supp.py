#!/usr/bin/env python3
"""Arxiv supplementary search for 2026-06-04 (newest first)."""
import urllib.parse, urllib.request, xml.etree.ElementTree as ET, json
from pathlib import Path

queries = [
    ('line1_benchmarks', '"paper reproduction" OR "research agent benchmark" OR "MLR-Bench" OR "EXP-Bench" OR "ReplicationBench"'),
    ('line2_autonomous_science', '"autonomous scientific research" OR "AI Scientist v2" OR "self-driving lab agent"'),
    ('line3_infrastructure', '"RO-Crate" OR "research artifact" OR "reproducibility crate" OR "agent harness"'),
    ('line4_ontologies', '"experiment protocol" OR "typed experiment specification" OR "executable research artifact" OR "agent-native"'),
    ('line5_case_studies', '"causal discovery" benchmark OR "time series causal" benchmark OR "robot manipulation" reproducibility benchmark'),
]

ns = {'a': 'http://www.w3.org/2005/Atom'}
out = []
for line, q in queries:
    url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({
        'search_query': 'all:' + q,
        'start': '0', 'max_results': '8',
        'sortBy': 'submittedDate', 'sortOrder': 'descending'
    })
    try:
        txt = urllib.request.urlopen(url, timeout=20).read().decode('utf-8', 'replace')
        root = ET.fromstring(txt)
        entries = []
        for e in root.findall('a:entry', ns):
            title = ' '.join((e.findtext('a:title', '', ns) or '').split())
            abs_ = ' '.join((e.findtext('a:summary', '', ns) or '').split())
            arx = e.findtext('a:id', '', ns)
            pub = e.findtext('a:published', '', ns)
            entries.append({'title': title, 'url': arx, 'published': pub, 'abstract': abs_[:500]})
        out.append({'line': line, 'query': q, 'url': url, 'entries': entries})
    except Exception as ex:
        out.append({'line': line, 'query': q, 'error': str(ex), 'entries': []})

Path('.research-os/paper-to-experiment-compiler/searches/arxiv_supp_20260604.json').write_text(
    json.dumps(out, ensure_ascii=False, indent=2), encoding='utf-8'
)
print(json.dumps({
    'queries': len(out),
    'entries': sum(len(x['entries']) for x in out)
}, ensure_ascii=False))
for r in out:
    print('\n##', r['line'])
    for e in r['entries'][:6]:
        print(' -', e['published'][:10], '|', e['title'][:90])
        print('   url:', e['url'])
