#!/usr/bin/env python3
"""
filter_known_papers.py
资产去重过滤器：对比候选论文与已知资产。

优先用 arXiv ID / DOI 做精确匹配（100% 可靠），
标题相似度仅作为无法用 ID 匹配时的 fallback。

用法:
  python3 filter_known_papers.py <candidates.json> [output.json]

输入 candidates.json 格式:
  {
    "candidates": [
      {
        "id": "D01",
        "title": "Bi-dexhands: Towards human-level bimanual dexterous manipulation",
        "year": 2023,
        "venue": "IEEE Robotics",
        "arxiv_id": "2310.xxxxx",   # 可选，但推荐提供
        "doi": "10.xxxx/xxxxx"       # 可选
      }
    ]
  }

  或者（无 ID 时）只用 title + year 做近似匹配:
  {
    "candidates": [
      {"id": "D01", "title": "Bi-dexhands: Towards human-level bimanual dexterous manipulation", "year": 2023}
    ]
  }

输出 output.json 格式:
  {
    "total": 8,
    "by_arxiv_id": { "2609_21723": { "status": "known", ... }, ... },
    "by_doi": { ... },
    "by_title": { ... },
    "already_known": [ ... ],
    "genuinely_new": [ ... ]
  }
"""

import json
import os
import re
import sys
from pathlib import Path

ASSETS_DIR = Path.home() / ".openclaw/workspace/.research-memory/papers/by-id"
GRAPH_DIR  = Path.home() / ".openclaw/workspace/.research-memory/graphs/exports"

# ── 已知资产加载 ────────────────────────────────────────────

def load_known_assets():
    """
    返回: {
        'arxiv': { '2609_21723': {title, file}, ... },
        'doi':   { '10.1234/xxxx': {title, file}, ... },
        'title_normalized': { 'vlbiman vision-language anchored...': {title, file}, ... }
    }
    """
    arxiv_map  = {}   # '2609_21723' -> {title, file}
    doi_map    = {}   # '10.xxxx/xxx' -> {title, file}
    title_map  = {}   # normalized_title -> {title, file}

    if ASSETS_DIR.exists():
        for f in sorted(ASSETS_DIR.glob("paper_*.json")):
            try:
                d = json.loads(f.read_text(encoding="utf-8"))
                title = d.get("title", "") or d.get("metadata", {}).get("title", "")
                if not title:
                    continue

                # arXiv ID（资产文件的 filename 本身就含有）
                m = re.match(r"paper_arxiv_(\d{4}_\d{5})\.json", f.name)
                if m:
                    arxiv_id = m.group(1)
                    arxiv_map[arxiv_id] = {"title": title, "file": f.name}

                # DOI
                doi = d.get("doi", "") or d.get("metadata", {}).get("doi", "")
                if doi:
                    doi_map[doi.lower()] = {"title": title, "file": f.name}

                # 标题 normalized（用于 fallback）
                norm = normalize_title(title)
                title_map[norm] = {"title": title, "file": f.name}

            except Exception:
                pass

    # 图谱中的论文（从中也能提取 title 做 title fallback）
    graph_files = sorted(GRAPH_DIR.glob("bimanual-microassembly-phd-graph-*.json"), reverse=True)
    if graph_files:
        try:
            gd = json.loads(graph_files[0].read_text(encoding="utf-8"))
            for node in gd.get("nodes", []):
                data = node.get("data", {})
                if data.get("type") == "paper":
                    title = data.get("title", "")
                    if title:
                        norm = normalize_title(title)
                        if norm not in title_map:
                            title_map[norm] = {"title": title, "file": "(graph)"}
        except Exception:
            pass

    return {"arxiv": arxiv_map, "doi": doi_map, "title": title_map}


# ── 标题归一化 ───────────────────────────────────────────────

DOMAIN_STOPWORDS = {
    "learning", "learningbased", "based", "towards", "toward",
    "bimanual", "manipulation", "manipulate", "robotic", "robot", "robots",
    "framework", "generalizable", "generalization", "dexterous", "dexterity",
    "policy", "policies", "model", "models",
    "multi", "task", "tasks", "skill", "skills",
    "human", "humans", "with", "from", "using", "via", "through",
    "efficient", "efficiently", "novel", "new", "approach", "method",
    "action", "actions", "control", "planning",
    "real", "world", "benchmark", "benchmarks",
    "horizon", "longhorizon", "horizons",
    "flexible", "flexibility", "deformable",
    "transfer", "transferable", "transferring",
    "interaction", "interactions", "interactive",
    "imitation", "reinforcement", "reinforce",
    "diffusion", "diffusionbased",
    "pretrained", "hierarchical", "hierarchy",
    "generative", "generation",
    "adaptive", "adaptation", "adapt",
    "sensor", "sensing", "sensors",
    "vision", "visual",
    "language", "language-based",
    "affordance", "affordances",
    "autonomous", "autonomy",
    "assembly", "assemblies",
    "grasping", "grasp",
    "teleoperation", "teleoperate",
    "simulation", "sim2real", "simtoreal",
    "precision", "accurate", "accuracy",
    "a", "an", "the", "for", "to", "of", "and", "in", "on", "by", "is", "are",
}


def normalize_title(title):
    """返回去除停用词后的关键词集合（str）"""
    words = set(re.findall(r"[a-z0-9]+", title.lower()))
    core = {w for w in words - DOMAIN_STOPWORDS if len(w) >= 5}
    return " ".join(sorted(core))


def title_similarity(t1_norm, t2_norm):
    """Jaccard of two normalized title strings."""
    ws1 = set(t1_norm.split())
    ws2 = set(t2_norm.split())
    if not ws1 or not ws2:
        return 0.0
    return len(ws1 & ws2) / len(ws1 | ws2)


# ── 核心去重逻辑 ─────────────────────────────────────────────

def classify_candidate(c, assets):
    """
    优先级:
    1. arXiv ID 精确匹配
    2. DOI 精确匹配
    3. 标题高度相似（Jaccard >= 0.40）→ 认为是重复
    """
    arxiv_id = c.get("arxiv_id", "").strip()
    doi      = c.get("doi", "").strip().lower()
    title    = c.get("title", "")
    cand_norm = normalize_title(title)

    # 1. arXiv ID 精确匹配
    if arxiv_id:
        # 支持 '2609_21723' 或 '2609.21723' 两种格式
        aid_normalized = arxiv_id.replace(".", "_")
        for key in [aid_normalized, arxiv_id]:
            if key in assets["arxiv"]:
                rec = assets["arxiv"][key]
                return "known", f"arXiv ID 精确匹配 → {rec['file']}", rec["file"], key

    # 2. DOI 精确匹配
    if doi and doi in assets["doi"]:
        rec = assets["doi"][doi]
        return "known", f"DOI 精确匹配 → {rec['file']}", rec["file"], f"doi:{doi}"

    # 3. 标题相似度 fallback
    for norm_title, rec in assets["title"].items():
        sim = title_similarity(cand_norm, norm_title)
        if sim >= 0.40:
            return "known", f"标题高度相似 (score={sim:.2f}) → {rec['file']}", rec["file"], norm_title

    return "new", "", "", ""


# ── 主函数 ──────────────────────────────────────────────────

def main():
    if len(sys.argv) >= 2 and sys.argv[1] != "-":
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            input_data = json.load(f)
        out_path = sys.argv[2] if len(sys.argv) >= 3 else None
    else:
        input_data = json.loads(sys.stdin.read())
        out_path = None

    candidates = input_data.get("candidates", [])
    if not candidates:
        result = {"total": 0, "already_known": [], "genuinely_new": []}
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return

    assets = load_known_assets()
    print(f"[filter] Loaded {len(assets['arxiv'])} arXiv IDs, {len(assets['doi'])} DOIs, {len(assets['title'])} titles", file=sys.stderr)

    already_known  = []
    genuinely_new  = []
    by_arxiv_id    = {}

    for c in candidates:
        status, reason, asset_file, match_key = classify_candidate(c, assets)
        entry = {
            "id":         c.get("id", ""),
            "title":      c.get("title", ""),
            "year":       c.get("year", ""),
            "venue":      c.get("venue", ""),
            "arxiv_id":   c.get("arxiv_id", ""),
            "doi":        c.get("doi", ""),
            "match_key":  match_key,
            "reason":     reason,
            "asset_file": asset_file,
        }
        if status == "known":
            already_known.append(entry)
        else:
            genuinely_new.append(entry)

    result = {
        "total":               len(candidates),
        "already_known_count": len(already_known),
        "genuinely_new_count": len(genuinely_new),
        "assets_indexed": {
            "arxiv": len(assets["arxiv"]),
            "doi":   len(assets["doi"]),
            "title": len(assets["title"]),
        },
        "already_known":  already_known,
        "genuinely_new":  genuinely_new,
    }

    output = json.dumps(result, indent=2, ensure_ascii=False)
    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"[filter] Done: {len(already_known)} known, {len(genuinely_new)} new → {out_path}")
    else:
        print(output)


if __name__ == "__main__":
    main()
