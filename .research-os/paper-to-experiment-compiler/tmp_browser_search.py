#!/usr/bin/env python3
"""Daily browser-based venue-first search for paper-to-experiment-compiler.
Generated for 2026-06-04.
"""
import asyncio, json, urllib.parse, time
from pathlib import Path
from playwright.async_api import async_playwright

QUERIES = [
  # === line 1: benchmarks/evals — focus on new 2026 venues & names not covered yesterday ===
  ("line1_benchmarks", "openreview", "site:openreview.net paper reproduction benchmark 2026 agent evaluation"),
  ("line1_benchmarks", "openreview_forum", "site:openreview.net/forum?id= research agent benchmark ICML 2026"),
  ("line1_benchmarks", "proceedings", "site:proceedings.mlr.press agent scientific research evaluation 2026"),
  ("line1_benchmarks", "neurips", "site:papers.nips.cc paper reproduction benchmark coding agent 2025"),
  ("line1_benchmarks", "corl_robotics", "site:corl.org learning from failure benchmark reproduction"),
  # === line 2: autonomous science — focus on what's new beyond AI-Researcher / ScienceBoard ===
  ("line2_autonomous_science", "openreview", "site:openreview.net autonomous research agent ML experiment 2026"),
  ("line2_autonomous_science", "openreview_forum", "site:openreview.net/forum?id= self-driving lab autonomous experimentation"),
  ("line2_autonomous_science", "proceedings", "site:proceedings.mlr.press autonomous machine learning experiment pipeline"),
  ("line2_autonomous_science", "neurips", "site:papers.nips.cc autonomous experiment LLM agent scientific discovery 2025"),
  # === line 3: reproducibility infrastructure — emphasize research object / crate / agent handoff ===
  ("line3_infrastructure", "openreview", "site:openreview.net research object reproducibility artifact packaging"),
  ("line3_infrastructure", "openreview_forum", "site:openreview.net/forum?id= RO-Crate ML experiment packaging"),
  ("line3_infrastructure", "neurips", "site:papers.nips.cc experiment tracking reproducibility ML benchmark 2025"),
  ("line3_infrastructure", "proceedings", "site:proceedings.mlr.press experiment pipeline tracking reproducibility"),
  # === line 4: ontologies / executable spec — direct language for the kernel ===
  ("line4_ontologies", "openreview", "site:openreview.net executable research artifact agent native"),
  ("line4_ontologies", "openreview_forum", "site:openreview.net/forum?id= typed experiment specification machine learning"),
  ("line4_ontologies", "proceedings", "site:proceedings.mlr.press structured experiment specification agent"),
  ("line4_ontologies", "neurips", "site:papers.nips.cc experiment ontology failure diagnosis agent 2025"),
  # === line 5: case studies — robot / causal / time series reproduction ===
  ("line5_case_studies", "openreview", "site:openreview.net robot manipulation benchmark reproducibility 2026"),
  ("line5_case_studies", "openreview_forum", "site:openreview.net/forum?id= causal discovery benchmark NeurIPS 2025 reproduction"),
  ("line5_case_studies", "robotics", "site:roboticsconference.org benchmark reproducible robot learning"),
  ("line5_case_studies", "ieee_ras", "site:ieee-ras.org reproducible benchmark robot manipulation"),
  ("line5_case_studies", "proceedings", "site:proceedings.mlr.press time series forecasting benchmark NeurIPS 2025"),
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
    async with async_playwright() as p:
        import requests
        ws = requests.get('http://127.0.0.1:18800/json/version', timeout=5).json()['webSocketDebuggerUrl']
        browser = await p.chromium.connect_over_cdp(ws)
        ctx = browser.contexts[0]
        # reuse first page if any, else create one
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
        out = Path('.research-os/paper-to-experiment-compiler/searches/search_20260604_browser_google.json')
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({
            'generated_at': '2026-06-04T07:25:00+08:00',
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
