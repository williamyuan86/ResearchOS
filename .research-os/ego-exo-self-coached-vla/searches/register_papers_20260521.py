#!/usr/bin/env python3
"""Register discovered papers into .research-memory/papers/by-id/"""
import json, os
from datetime import datetime

RESULTS_DIR = "/home/wyuan/.openclaw/workspace/.research-os/ego-exo-self-coached-vla/searches"
PAPERS_DIR = "/home/wyuan/.openclaw/workspace/.research-memory/papers/by-id"
os.makedirs(PAPERS_DIR, exist_ok=True)

with open(f"{RESULTS_DIR}/targeted_search_20260521.json") as f:
    data = json.load(f)

registered = 0
already_existed = 0
project_papers = []

for p in data['papers']:
    aid = p['arxiv_id']
    fname = f"paper_arxiv_{aid.replace('.', '_')}.json"
    fpath = os.path.join(PAPERS_DIR, fname)
    
    if os.path.exists(fpath):
        already_existed += 1
        continue
    
    paper_entry = {
        "schema_version": "2.0.0",
        "paper_id": f"paper_arxiv_{aid.replace('.', '_')}",
        "arxiv_id": aid,
        "title": p['title'],
        "authors": p['authors'],
        "published": p['published'],
        "primary_category": p['category'],
        "abstract_snippet": p['abstract_snippet'],
        "discovered_at": datetime.now().isoformat(),
        "discovered_via": "arxiv_api_cs_category_search",
        "discovery_project": "proj_ego-exo-self-coached-vla",
        "triage_status": "pending",
        "open_source_code": {"available": False, "notes": "not yet checked"}
    }
    
    with open(fpath, 'w') as f:
        json.dump(paper_entry, f, indent=2, ensure_ascii=False)
    registered += 1
    project_papers.append(paper_entry['paper_id'])

print(f"Registered: {registered} new papers")
print(f"Already existed: {already_existed}")

proj_list = {
    "project_id": "proj_ego-exo-self-coached-vla",
    "updated_at": datetime.now().isoformat(),
    "total_registered": registered + already_existed,
    "new_this_run": registered,
    "paper_ids": project_papers if registered > 0 else []
}

with open(f"{RESULTS_DIR}/project_papers_20260521.json", 'w') as f:
    json.dump(proj_list, f, indent=2, ensure_ascii=False)
print(f"Registered paper IDs: {project_papers[:5]}...")
