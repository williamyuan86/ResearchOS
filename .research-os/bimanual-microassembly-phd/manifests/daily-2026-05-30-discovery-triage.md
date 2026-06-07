{
  "schema_version": "1.0.0",
  "project": "bimanual-microassembly-phd",
  "date": "2026-05-30",
  "discovery_session": "daily",
  "total_candidates_found": 5,
  "candidates": [
    {
      "id": "D01",
      "title": "BiNoMaP: Learning Category-Level Bimanual Non-Prehensile Manipulation Primitives",
      "year": 2025,
      "venue": "arXiv (under review)",
      "arxiv_id": "2509.21256",
      "source": "OpenReview search",
      "triage_status": "DEEP_READ",
      "triage_reason": "直接相关：双臂非抓取操作是精密插入基础；类别级泛化能力；跨本体迁移验证",
      "deepscan_status": "completed"
    },
    {
      "id": "D02",
      "title": "VLBiMan: Vision-Language Anchored One-Shot Demonstration Enables Generalizable Bimanual Robotic Manipulation",
      "year": 2026,
      "venue": "ICLR 2026",
      "openreview_id": "he86smZzRk",
      "source": "OpenReview search",
      "triage_status": "ALREADY_KNOWN",
      "triage_reason": "标题高度相似匹配 → paper_arxiv_2509_21723.json",
      "deepscan_status": "skipped"
    },
    {
      "id": "D03",
      "title": "ViPRA: Video Prediction for Robot Actions",
      "year": 2026,
      "venue": "ICLR 2026",
      "openreview_id": "w3Ik8HUyTT",
      "source": "OpenReview search",
      "triage_status": "DEEP_READ",
      "triage_reason": "高相关：流匹配高频控制+跨本体双臂迁移+仅需100-200示教",
      "deepscan_status": "completed"
    },
    {
      "id": "D04",
      "title": "Rethinking Bimanual Robotic Manipulation: Learning with Decoupled Interaction Framework",
      "year": 2025,
      "venue": "arXiv",
      "arxiv_id": "2503.09186",
      "source": "OpenReview search",
      "triage_status": "ALREADY_KNOWN",
      "triage_reason": "arXiv ID精确匹配 → paper_arxiv_2503_09186.json",
      "deepscan_status": "skipped"
    }
  ],
  "filter_results": {
    "filter_script": "filter_known_papers.py",
    "total_input": 4,
    "already_known_count": 2,
    "genuinely_new_count": 2
  },
  "search_queries_used": [
    "site:openreview.net \"bimanual\" OR \"dual-arm\" robot manipulation 2025 2026 NeurIPS ICLR",
    "site:openreview.net \"deformable object\" OR \"cable\" OR \"cloth\" robot manipulation 2025 2026",
    "site:openreview.net Sergey Levine OR Chelsea Finn robot learning manipulation 2025 2026",
    "site:openreview.net \"bimanual\" OR \"dual-arm\" ICLR 2026",
    "Hacker News robotics/AI papers (news.ycombinator.com)"
  ],
  "browser_resource_report": {
    "cleanup_status": "already_closed",
    "tabs_closed": 0,
    "tabs_after": 0,
    "reused_existing_tabs": true,
    "leaked_tabs_detected": false,
    "note": "Browser was restarted mid-session due to timeout; all task tabs were cleaned before restart."
  }
}