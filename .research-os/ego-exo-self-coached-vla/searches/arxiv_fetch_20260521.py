import urllib.request, urllib.parse, json, sys, os, re, time, html
from datetime import datetime, timezone, timedelta

RESULTS_DIR = "/home/wyuan/.openclaw/workspace/.research-os/ego-exo-self-coached-vla/searches"

queries = [
    ("ego-exo robot manipulation skill", "ego-exo-robot"),
    ("VLM reward robot manipulation", "vlm-reward"),
    ("VLA self-improve self-correct robot", "vla-self"),
    ("hindsight replay language robot manipulation", "her-lang"),
    ("third-person first-person robot learning instruction", "exo2ego"),
    ("skill schema executable robot manipulation", "skill-schema"),
    ("critique-conditioned hindsight replay", "critique-replay"),
]

all_new_papers = []
seen_ids = set()

# Load previously discovered paper IDs
prev_ids_path = os.path.join(RESULTS_DIR, "..", "daily", "2026-05-20-cron.md")
prev_papers = set()
if os.path.exists(prev_ids_path):
    with open(prev_ids_path) as f:
        content = f.read()
        for m in re.finditer(r'arXiv/(\d{4}\.\d+)', content):
            prev_papers.add(m.group(1))
        for m in re.finditer(r'(\d{4}\.\d+)', content):
            if re.match(r'\d{4}\.\d{5}', m.group(1)):
                prev_papers.add(m.group(1))

print(f"Previously discovered arXiv IDs: {len(prev_papers)}")

for query, label in queries:
    safe_q = urllib.parse.quote(query)
    url = f"http://export.arxiv.org/api/query?search_query=all:{safe_q}&sortBy=submittedDate&sortOrder=descending&max_results=10"
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'ResearchOS/2.4'})
        resp = urllib.request.urlopen(req, timeout=30)
        xml = resp.read().decode('utf-8')
        
        # Save raw XML
        os.makedirs(RESULTS_DIR, exist_ok=True)
        with open(os.path.join(RESULTS_DIR, f"arxiv_{label}_{datetime.now().strftime('%Y%m%d')}.xml"), 'w') as f:
            f.write(xml)
        
        # Parse entries
        entries = re.findall(r'<entry>(.*?)</entry>', xml, re.DOTALL)
        new_count = 0
        for entry in entries:
            title_m = re.search(r'<title>(.*?)</title>', entry, re.DOTALL)
            id_m = re.search(r'<id>(.*?)</id>', entry)
            abstract_m = re.search(r'<summary>(.*?)</summary>', entry, re.DOTALL)
            published_m = re.search(r'<published>(.*?)</published>', entry)
            
            if not title_m or not id_m:
                continue
            
            title = html.unescape(title_m.group(1).strip().replace('\n', ' '))
            arxiv_id = id_m.group(1).strip()
            arxiv_id = arxiv_id.split('/')[-1].split('v')[0] if 'arxiv' in arxiv_id else arxiv_id.split('/')[-1]
            arxiv_id = arxiv_id.split('v')[0]  # Remove version
            
            if arxiv_id in seen_ids:
                continue
            seen_ids.add(arxiv_id)
            
            abstract = html.unescape(abstract_m.group(1).strip().replace('\n', ' '))[:500] if abstract_m else ""
            published = published_m.group(1).strip()[:10] if published_m else "unknown"
            
            is_new = arxiv_id not in prev_papers
            if is_new:
                new_count += 1
            
            all_new_papers.append({
                "arxiv_id": arxiv_id,
                "title": title,
                "published": published,
                "abstract_snippet": abstract[:300],
                "is_new_since_yesterday": is_new,
                "search_query": label
            })
        
        print(f"  {label}: {len(entries)} entries, {new_count} new")
        
    except Exception as e:
        print(f"  {label}: ERROR - {e}")
    
    time.sleep(4)  # arXiv rate limit

# Output summary
print(f"\n=== Summary ===")
print(f"Total unique papers: {len(all_new_papers)}")
print(f"New since yesterday: {sum(1 for p in all_new_papers if p['is_new_since_yesterday'])}")

# Save results
output = {
    "timestamp": datetime.now().isoformat(),
    "total_unique": len(all_new_papers),
    "new_since_last_run": sum(1 for p in all_new_papers if p['is_new_since_yesterday']),
    "papers": all_new_papers
}

with open(os.path.join(RESULTS_DIR, "search_results_20260521.json"), 'w') as f:
    json.dump(output, f, indent=2, ensure_ascii=False)

print(f"\nResults saved to: search_results_20260521.json")
