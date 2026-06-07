#!/usr/bin/env python3
"""More targeted arXiv search in cs.RO / cs.CV / cs.AI categories."""
import urllib.request, urllib.parse, json, re, time, html
from datetime import datetime

RESULTS_DIR = "/home/wyuan/.openclaw/workspace/.research-os/ego-exo-self-coached-vla/searches"

queries = [
    ("cat:cs.RO AND all:ego-exo AND all:robot", "csro-ego-exo"),
    ("cat:cs.RO AND (all:VLM OR all:vision-language) AND all:reward AND all:manipulation", "csro-vlm-reward"),
    ("cat:cs.RO AND all:self-improve AND all:robot AND all:policy", "csro-self-improve"),
    ("cat:cs.RO AND (all:third-person OR all:exo) AND (all:first-person OR all:ego)", "csro-ego-exo-xview"),
    ("cat:cs.RO AND all:skill AND all:schema AND all:manipulation", "csro-skill-schema"),
    ("cat:cs.RO AND (all:hindsight OR all:critique) AND (all:replay OR all:correction)", "csro-hindsight-critique"),
    ("cat:cs.CV AND all:ego-exo AND all:video AND all:instruction", "cscv-ego-exo-video"),
    ("cat:cs.AI AND all:VLA AND all:robot AND all:training", "csai-vla-training"),
    ("cat:cs.RO AND all:imitation AND all:cross-view AND all:robot", "csro-imitation-crossview"),
    ("cat:cs.RO AND all:reward AND all:model AND all:robot AND all:manipulation", "csro-reward-model"),
]

seen_ids = set()
all_papers = []

for query, label in queries:
    safe_q = urllib.parse.quote(query)
    url = f"http://export.arxiv.org/api/query?search_query={safe_q}&sortBy=submittedDate&sortOrder=descending&max_results=10"
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'ResearchOS/2.4'})
        resp = urllib.request.urlopen(req, timeout=30)
        xml = resp.read().decode('utf-8')
        
        entries = re.findall(r'<entry>(.*?)</entry>', xml, re.DOTALL)
        for entry in entries:
            title_m = re.search(r'<title>(.*?)</title>', entry, re.DOTALL)
            id_m = re.search(r'<id>(.*?)</id>', entry)
            abstract_m = re.search(r'<summary>(.*?)</summary>', entry, re.DOTALL)
            published_m = re.search(r'<published>(.*?)</published>', entry)
            authors_m = re.findall(r'<name>(.*?)</name>', entry)
            categories_m = re.search(r'<arxiv:primary_category.*?term="(.*?)"', entry)
            
            if not title_m or not id_m:
                continue
            
            arxiv_id = id_m.group(1).strip()
            arxiv_id = arxiv_id.split('/')[-1].split('v')[0]
            
            if arxiv_id in seen_ids:
                continue
            seen_ids.add(arxiv_id)
            
            title = html.unescape(title_m.group(1).strip().replace('\n', ' '))
            abstract = html.unescape(abstract_m.group(1).strip().replace('\n', ' '))[:500] if abstract_m else ""
            published = published_m.group(1).strip()[:10] if published_m else "unknown"
            authors = [html.unescape(a.strip()) for a in authors_m[:5]]
            category = categories_m.group(1) if categories_m else "unknown"
            
            all_papers.append({
                "arxiv_id": arxiv_id,
                "title": title,
                "published": published,
                "authors": authors,
                "category": category,
                "abstract_snippet": abstract[:300],
                "search_query": label
            })
        
        print(f"  {label}: {len(entries)} entries")
        
    except Exception as e:
        print(f"  {label}: ERROR - {e}")
    
    time.sleep(4)

# Save results
print(f"\nTotal unique: {len(all_papers)}")
output = {
    "timestamp": datetime.now().isoformat(),
    "total_unique": len(all_papers),
    "papers": all_papers
}
with open(f"{RESULTS_DIR}/targeted_search_20260521.json", 'w') as f:
    json.dump(output, f, indent=2, ensure_ascii=False)

# Print high-relevance candidates
print("\n=== HIGH-RELEVANCE CANDIDATES ===")
for p in all_papers:
    title_lower = p['title'].lower()
    keywords = ['ego', 'exo', 'robot', 'manipulation', 'vla', 'vlm', 'reward', 'critique', 
                'skill', 'imitation', 'hindsight', 'first-person', 'third-person', 'instruction']
    score = sum(1 for kw in keywords if kw in title_lower)
    if score >= 2:
        print(f"  [{p['arxiv_id']}] ({p['published']}) {p['title'][:100]}")
        print(f"    authors: {', '.join(p['authors'][:4])}")
        print(f"    cat: {p['category']}")
        print()
