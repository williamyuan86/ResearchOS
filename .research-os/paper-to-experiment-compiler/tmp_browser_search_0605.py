#!/usr/bin/env python3
"""Daily browser-based venue-first search for paper-to-experiment-compiler.
Generated for 2026-06-05.

Strategy vs 2026-06-04:
- Add fresh 2026-06-04/05 content queries
- Emphasize spec/typed/ontology language, failure diagnosis, executable protocol
- New queries: KDD 2026 D&B (just opened Cycle 2), NeurIPS 2026 D&B, ICML 2026 results,
  AutoReproduce (the direct competitor, now back on OpenReview), typed executable
  protocol, executable DAG, structured failure memory
"""
import asyncio, json, urllib.parse
from pathlib import Path
from playwright.async_api import async_playwright

QUERIES = [
  # === line 1: benchmarks/evals — KDD 2026 D&B, ICML 2026 final, NeurIPS 2026 D&B, RExBench/MLE-Agent/AutoReproduce ===
  ("line1_benchmarks", "openreview", "site:openreview.net KDD 2026 Datasets Benchmarks Track"),
  ("line1_benchmarks", "openreview_forum", "site:openreview.net/forum?id= paper reproduction benchmark agent 2026"),
  ("line1_benchmarks", "proceedings", "site:proceedings.mlr.press research agent experiment evaluation 2026"),
  ("line1_benchmarks", "neurips", "site:papers.nips.cc AI research agent experiment evaluation 2025"),
  ("line1_benchmarks", "openreview", "site:openreview.net AutoReproduce 2026 multi-agent reproduction"),
  # === line 2: autonomous science — what is new past AI-Researcher / ScienceBoard / R&D-Agent ===
  ("line2_autonomous_science", "openreview", "site:openreview.net scientific discovery agent LLM 2026 oral spotlight"),
  ("line2_autonomous_science", "openreview_forum", "site:openreview.net/forum?id= autonomous experimentation hypothesis generation 2026"),
  ("line2_autonomous_science", "proceedings", "site:proceedings.mlr.press AI scientist autonomous end-to-end research 2026"),
  ("line2_autonomous_science", "openreview", "site:openreview.net cycle researcher machine learning engineering agent"),
  # === line 3: reproducibility infrastructure — RO-Crate, experiment tracking, research object ===
  ("line3_infrastructure", "openreview", "site:openreview.net RO-Crate research object computational reproducibility 2026"),
  ("line3_infrastructure", "openreview_forum", "site:openreview.net/forum?id= experiment tracking provenance machine learning 2026"),
  ("line3_infrastructure", "neurips", "site:papers.nips.cc experiment reproducibility infrastructure benchmark 2025"),
  ("line3_infrastructure", "openreview", "site:openreview.net DVC Hydra MLflow reproducibility benchmark evaluation"),
  # === line 4: ontologies / typed executable / failure diagnosis — the kernel's core ===
  ("line4_ontologies", "openreview", "site:openreview.net typed executable protocol experiment specification"),
  ("line4_ontologies", "openreview_forum", "site:openreview.net/forum?id= failure diagnosis ontology machine learning agent"),
  ("line4_ontologies", "proceedings", "site:proceedings.mlr.press structured experiment specification machine learning"),
  ("line4_ontologies", "openreview", "site:openreview.net executable DAG experiment pipeline agent"),
  # === line 5: case studies — robot / causal / time series / vision reproduction 2026 ===
  ("line5_case_studies", "openreview", "site:openreview.net robot learning benchmark reproducible 2026 ICLR oral"),
  ("line5_case_studies", "openreview_forum", "site:openreview.net/forum?id= causal discovery benchmark ICML NeurIPS 2026"),
  ("line5_case_studies", "robotics", "site:roboticsconference.org CoRL 2026 paper benchmark reproducible learning"),
  ("line5_case_studies", "openreview", "site:openreview.net time series forecasting benchmark evaluation 2026"),
  ("line5_case_studies", "openreview", "site:openreview.net vision benchmark reproducibility agent 2026"),
]

async def extract_google(page):
    return await page.evaluate(r"""
    () => {
      const out = [];
      const seen = new Set();
      function clean(u){
        try {
          if (u.startsWith('/url?')) {
            const p = new URL('https://www.google.com'+u).searchParams;
            u = p.get('q') || u;
          }
          return u;
        } catch(e){ return u; }
      }
      const anchors = Array.from(document.querySelectorAll('a'));
      for (const a of anchors) {
        const h3 = a.querySelector('h3');
        if (!h3) continue;
        let url = clean(a.getAttribute('href') || '');
        if (!url.startsWith('http')) continue;
        if (url.includes('google.com/search') || url.includes('webcache')) continue;
        const title = h3.innerText.trim();
        let node = a.closest('div[data-sokoban-container]') || a.closest('div.g') || a.parentElement;
        let snippet = '';
        if (node) {
          const sn = node.querySelector('[data-sncf], .VwiC3b, .IsZvec, span') || node;
          snippet = (sn.innerText || '').replace(/\s+/g,' ').trim().slice(0, 500);
        }
        const key = url.split('#')[0];
        if (title && !seen.has(key)) { seen.add(key); out.push({title, url, snippet}); }
      }
      return out.slice(0, 10);
    }
    """)

async def main():
    import requests
    ws = requests.get('http://127.0.0.1:18800/json/version', timeout=5).json()['webSocketDebuggerUrl']
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp(ws)
        ctx = browser.contexts[0]
        page = ctx.pages[0] if ctx.pages else await ctx.new_page()
        results = []
        for line, qtype, query in QUERIES:
            url = 'https://www.google.com/search?' + urllib.parse.urlencode({'q': query, 'hl': 'en', 'num': '10'})
            try:
                await page.goto(url, wait_until='domcontentloaded', timeout=25000)
                await page.wait_for_timeout(1800)
                title = await page.title()
                text = (await page.locator('body').inner_text(timeout=5000))[:2000]
                blocked = ('unusual traffic' in text.lower() or 'captcha' in text.lower() or 'sorry' in page.url)
                items = [] if blocked else await extract_google(page)
                results.append({'line':line,'query_type':qtype,'query':query,'url':page.url,'page_title':title,'blocked':blocked,'result_count':len(items),'results':items})
            except Exception as e:
                results.append({'line':line,'query_type':qtype,'query':query,'error':str(e),'results':[]})
            await page.wait_for_timeout(700)
        out = Path('.research-os/paper-to-experiment-compiler/searches/search_20260605_browser_google.json')
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({
            'generated_at': '2026-06-05T07:42:00+08:00',
            'engine': 'google_browser_cdp_reused_single_tab',
            'queries': results
        }, ensure_ascii=False, indent=2), encoding='utf-8')
        print(out)
        print(json.dumps({
            'queries': len(results),
            'nonempty': sum(1 for r in results if r.get('result_count', 0) > 0),
            'blocked': sum(1 for r in results if r.get('blocked'))
        }, ensure_ascii=False))

asyncio.run(main())
