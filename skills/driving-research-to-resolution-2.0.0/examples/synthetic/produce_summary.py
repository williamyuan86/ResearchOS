from __future__ import annotations
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--output-dir", type=Path, required=True)
args = parser.parse_args()
args.output_dir.mkdir(parents=True, exist_ok=True)
(args.output_dir / "summary.json").write_text(
    json.dumps({"metrics": {"score": 0.9}, "provenance": {"synthetic": True}}),
    encoding="utf-8",
)
