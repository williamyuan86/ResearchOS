#!/bin/bash
# Ego-Exo Self-Coached VLA - Daily Discovery Cron
# Runs paper-discovery + paper-triage + knowledge-graph-builder at 06:00 CST daily

PROJECT_DIR="/home/wyuan/.openclaw/workspace/.research-os/ego-exo-self-coached-vla"
SEARCH_LINES=(
  "ego-exo video robot skill schema executable"
  "third-person to first-person robot learning instructional video"
  "VLM reward robot manipulation critique-conditioned"
  "hindsight experience replay language robot"
  "CALVIN open drawer robot manipulation"
)

echo "=== [$(date)] Ego-Exo Self-Coached VLA Daily Discovery ==="
echo "Project: proj_ego-exo-self-coached-vla"
echo "Search lines: ${SEARCH_LINES[*]}"

# Placeholder for actual skill invocation
# In production, this would invoke paper-discovery via openclaw sessions
echo "Status: cron job initialized"
echo "Next run: tomorrow 06:00 CST"
