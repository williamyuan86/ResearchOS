#!/usr/bin/env python3
import asyncio, json, time, urllib.parse, re
from pathlib import Path
from playwright.async_api import async_playwright

PROJECT = Path('/home/wyuan/.openclaw/workspace/.research-os/ego-exo-self-coached-vla')
OUT = PROJECT / 'searches' / 'search_20260602_venue_first.json'

core_lines = [
    ("L1", "ego-exo video robot skill schema executable", [
        'site:openreview.net "ego-exo" video robot skill schema executable',
        'site:openreview.net/forum?id= ego exo robot skill schema video',
        'site:roboticsconference.org OR site:corl.org OR site:ras.papercept.net ego exo robot skill schema video',
    ]),
    ("L2", "third-person to first-person robot learning instructional video", [
        'site:openreview.net "third-person" "first-person" robot learning instructional video',
        'site:openreview.net/forum?id= "third person" "first person" robot learning video',
        'site:roboticsconference.org OR site:corl.org OR site:ras.papercept.net OR site:proceedings.mlr.press "third-person" robot learning video',
    ]),
    ("L3", "VLM reward robot manipulation critique-conditioned", [
        'site:openreview.net "VLM reward" robot manipulation critique conditioned',
        'site:openreview.net/forum?id= "VLM" "reward" "robot manipulation"',
        'site:papers.nips.cc OR site:proceedings.mlr.press OR site:corl.org "VLM reward" robot manipulation',
    ]),
    ("L4", "hindsight experience replay language robot", [
        'site:openreview.net "hindsight experience replay" language robot manipulation',
        'site:openreview.net/forum?id= "hindsight" "language" "robot manipulation"',
        'site:papers.nips.cc OR site:proceedings.mlr.press OR site:corl.org "hindsight experience replay" robot',
    ]),
    ("L5", "CALVIN open drawer robot manipulation", [
        'site:openreview.net CALVIN "open drawer" robot manipulation',
        'site:openreview.net/forum?id= CALVIN "open drawer" robot manipulation',
        'site:papers.nips.cc OR site:proceedings.mlr.press OR site:roboticsconference.org OR site:corl.org CALVIN "open drawer" robot',
    ]),
]

async def extract_results(page):
    # Google DOM varies; extract h3 anchors and nearby snippets.
    return await page.evaluate(r'''
    () => {
      const out = [];
      const seen = new Set();
      for (const h3 of document.querySelectorAll('h3')) {
        const a = h3.closest('a');
        if (!a || !a.href) continue;
        let url = a.href;
        try {
          const u = new URL(url);
          if (u.pathname === '/url' && u.searchParams.get('q')) url = u.searchParams.get('q');
        } catch(e) {}
        if (seen.has(url)) continue;
        seen.add(url);
        let block = h3.closest('div');
        for (let i=0; i<4 && block && (block.innerText||'').length < 180; i++) block = block.parentElement;
        const text = (block && block.innerText ? block.innerText : h3.innerText).replace(/\s+/g,' ').trim();
        out.push({title: h3.innerText.trim(), url, snippet: text.slice(0, 800)});
      }
      const noResults = document.body.innerText.includes('did not match any documents') || document.body.innerText.includes('No results found');
      return {noResults, results: out.slice(0,10), pageTitle: document.title, url: location.href};
    }
    ''')

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.connect_over_cdp('http://127.0.0.1:18800')
        ctx = browser.contexts[0] if browser.contexts else await browser.new_context()
        page = ctx.pages[0] if ctx.pages else await ctx.new_page()
        all_records = []
        for line_id, line, queries in core_lines:
            for qi, q in enumerate(queries, 1):
                url = 'https://www.google.com/search?num=10&hl=en&q=' + urllib.parse.quote_plus(q)
                print(f'[{line_id}.{qi}] {q}', flush=True)
                try:
                    await page.goto(url, wait_until='domcontentloaded', timeout=30000)
                    await page.wait_for_timeout(2500)
                    data = await extract_results(page)
                except Exception as e:
                    data = {'error': repr(e), 'noResults': None, 'results': [], 'url': url, 'pageTitle': ''}
                all_records.append({
                    'line_id': line_id,
                    'core_query': line,
                    'query': q,
                    'query_type': 'openreview' if 'site:openreview.net ' in q else ('openreview_forum' if 'site:openreview.net/forum?id=' in q else 'official_proceedings'),
                    'timestamp': time.strftime('%Y-%m-%dT%H:%M:%S%z'),
                    **data,
                })
                await page.wait_for_timeout(1200)
        OUT.write_text(json.dumps({'generated_at': time.strftime('%Y-%m-%dT%H:%M:%S%z'), 'records': all_records}, ensure_ascii=False, indent=2), encoding='utf-8')
        print('WROTE', OUT)
        # Keep only one page for now; final cleanup happens separately.
        await browser.close()

if __name__ == '__main__':
    asyncio.run(main())
