---
name: "multi-search-engine"
description: "Multi search engine integration with local SearXNG + CN + global engines. Supports advanced search operators, time filters, site search, privacy engines, and WolframAlpha knowledge queries. No API keys required for the default local route."
---

# Multi Search Engine v2.0.1

Integration of local SearXNG plus multiple CN/global search engines for web crawling.

## Browser Resource Policy

When a search route uses a browser-rendered search page rather than a pure HTTP/API response, treat every opened page as leased.

Hard rules:
- Reuse one search-result tab per engine/domain; do not open one tab per query or result page.
- Extract search results, persist URLs/snippets, then navigate the same tab to the next query or close it.
- Candidate detail pages are transient. Read them, extract metadata, then close/recycle the tab.
- Keep at most 6 total browser tabs and at most 2 tabs per domain during search workflows.
- Close blank pages, CAPTCHA/error pages, duplicate domain tabs, and task-created pages before opening another page.
- If using `web-pilot`, prefer `read_page.py` for one-shot reads and `browser_session.py cleanup` between batches.

## Workspace Default

- **Primary**: Local SearXNG → `http://localhost:54280/search` with `engines=baidu,360search,bing,mojeek`
- **Chinese fallback**: Baidu → 360 → Sogou
- **Global fallback**: Bing → Mojeek → DuckDuckGo → Google
- **Brave**: disabled in this workspace
- **Optional extra engine**: `sogou` works alone, but can be unstable in some combined queries

## Search Engines

### Local (1)
- **SearXNG**: `http://localhost:54280/search?q={keyword}&format=json&engines=baidu,360search,bing`

### Domestic (8)
- **Baidu**: `https://www.baidu.com/s?wd={keyword}`
- **Bing CN**: `https://cn.bing.com/search?q={keyword}&ensearch=0`
- **Bing INT**: `https://cn.bing.com/search?q={keyword}&ensearch=1`
- **360**: `https://www.so.com/s?q={keyword}`
- **Sogou**: `https://sogou.com/web?query={keyword}`
- **WeChat**: `https://wx.sogou.com/weixin?type=2&query={keyword}`
- **Toutiao**: `https://so.toutiao.com/search?keyword={keyword}`
- **Jisilu**: `https://www.jisilu.cn/explore/?keyword={keyword}`

### International (8)
- **Bing**: `https://www.bing.com/search?q={keyword}`
- **DuckDuckGo**: `https://duckduckgo.com/html/?q={keyword}`
- **Google**: `https://www.google.com/search?q={keyword}`
- **Google HK**: `https://www.google.com.hk/search?q={keyword}`
- **Mojeek**: `https://www.mojeek.com/search?q={keyword}`
- **Yahoo**: `https://search.yahoo.com/search?p={keyword}`
- **Startpage**: `https://www.startpage.com/sp/search?query={keyword}`
- **Ecosia**: `https://www.ecosia.org/search?q={keyword}`
- **Qwant**: `https://www.qwant.com/?q={keyword}`
- **WolframAlpha**: `https://www.wolframalpha.com/input?i={keyword}`

## Quick Examples

```javascript
// Workspace default local search
web_fetch({"url": "http://localhost:54280/search?q=python+tutorial&format=json&engines=baidu,360search,bing,mojeek"})

// Site-specific
web_fetch({"url": "https://www.google.com/search?q=site:github.com+react"})

// File type
web_fetch({"url": "https://www.google.com/search?q=machine+learning+filetype:pdf"})

// Privacy search
web_fetch({"url": "https://duckduckgo.com/html/?q=privacy+tools"})

// Knowledge calculation
web_fetch({"url": "https://www.wolframalpha.com/input?i=100+USD+to+CNY"})
```

## Academic Venue Search Defaults

For paper discovery, do not default to arXiv-only search. Top-conference searches should use venue-first site queries before arXiv fallback:

- `site:openreview.net <query>`
- `site:openreview.net/forum?id= <query>`
- `site:papers.nips.cc <query>`
- `site:proceedings.mlr.press <query>`
- Robotics as relevant: `site:roboticsconference.org`, `site:corl.org`, `site:ieee-ras.org`, `site:ras.papercept.net`

Use arXiv for newest preprints, PDF/ID lookup, and deduplication, not as the only source unless explicitly requested.

## Advanced Operators

| Operator | Example | Description |
|----------|---------|-------------|
| `site:` | `site:github.com python` | Search within site |
| `filetype:` | `filetype:pdf report` | Specific file type |
| `""` | `"machine learning"` | Exact match |
| `-` | `python -snake` | Exclude term |
| `OR` | `cat OR dog` | Either term |

## Time Filters

| Parameter | Description |
|-----------|-------------|
| `tbs=qdr:h` | Past hour |
| `tbs=qdr:d` | Past day |
| `tbs=qdr:w` | Past week |
| `tbs=qdr:m` | Past month |
| `tbs=qdr:y` | Past year |

## Privacy / Meta Engines

- **SearXNG**: Self-hosted metasearch
- **DuckDuckGo**: No tracking
- **Startpage**: Google results + privacy
- **Qwant**: EU GDPR compliant

## Bangs Shortcuts (DuckDuckGo)

| Bang | Destination |
|------|-------------|
| `!g` | Google |
| `!gh` | GitHub |
| `!so` | Stack Overflow |
| `!w` | Wikipedia |
| `!yt` | YouTube |

## WolframAlpha Queries

- Math: `integrate x^2 dx`
- Conversion: `100 USD to CNY`
- Stocks: `AAPL stock`
- Weather: `weather in Beijing`

## Documentation

- `references/advanced-search.md` - Domestic search guide
- `references/international-search.md` - International search guide
- `CHANGELOG.md` - Version history

## License

MIT
