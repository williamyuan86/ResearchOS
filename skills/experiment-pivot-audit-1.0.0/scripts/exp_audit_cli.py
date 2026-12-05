#!/usr/bin/env python3
"""CLI utilities for experiment-pivot-audit.

Provides deterministic local checks using Python stdlib only:
- split-audit: Verifies split disjointness and optional raw-file SHA-256 deduplication.
- ablation-gap: Decomposes gains across baseline chains to catch readout/null confounding.
- paired-stats: Computes paired seed differences, win/tie/loss counts, pooled TP/FP/FN,
  exact-set recovery, and paired bootstrap 95% confidence intervals.
"""

import argparse
import csv
import hashlib
import json
import math
import os
import random
import sys
from collections import defaultdict


def write_output(data, output_file):
    """Writes structured JSON output to disk and prints a concise status line."""
    try:
        parent = os.path.dirname(os.path.abspath(output_file))
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(output_file, "w", encoding="utf-8", newline="\n") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Success! Data written to: {output_file}")
    except (OSError, TypeError) as exc:
        print(f"Error writing to file {output_file}: {exc}", file=sys.stderr)
        sys.exit(1)


def _load_rows(path):
    if not os.path.exists(path):
        print(f"Input file not found: {path}", file=sys.stderr)
        sys.exit(1)
    ext = os.path.splitext(path)[1].lower()
    if ext == ".json":
        with open(path, "r", encoding="utf-8") as f:
            payload = json.load(f)
        if isinstance(payload, list):
            return payload
        if isinstance(payload, dict) and "rows" in payload and isinstance(payload["rows"], list):
            return payload["rows"]
        raise ValueError(f"JSON input {path} must be a list of objects or contain a 'rows' list.")
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def _sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def cmd_split_audit(args):
    rows = _load_rows(args.manifest)
    base_dir = args.base_dir or os.path.dirname(os.path.abspath(args.manifest))

    split_counts = defaultdict(int)
    id_to_splits = defaultdict(set)
    within_split_dups = defaultdict(list)
    seen_in_split = defaultdict(set)
    hash_to_splits = defaultdict(set)
    hash_within_split_dups = defaultdict(list)
    seen_hash_in_split = defaultdict(set)
    missing_files = []

    for idx, row in enumerate(rows):
        if args.split_col not in row or args.id_or_path_col not in row:
            print(
                f"Missing required column '{args.split_col}' or '{args.id_or_path_col}' at row {idx}.",
                file=sys.stderr,
            )
            sys.exit(1)
        sp = str(row[args.split_col]).strip()
        ident = str(row[args.id_or_path_col]).strip()
        split_counts[sp] += 1
        if ident in seen_in_split[sp]:
            within_split_dups[sp].append(ident)
        seen_in_split[sp].add(ident)
        id_to_splits[ident].add(sp)

        if args.hash_files:
            fpath = ident if os.path.isabs(ident) else os.path.join(base_dir, ident)
            if not os.path.exists(fpath):
                missing_files.append(fpath)
                continue
            digest = _sha256_file(fpath)
            if digest in seen_hash_in_split[sp]:
                hash_within_split_dups[sp].append({"id": ident, "sha256": digest})
            seen_hash_in_split[sp].add(digest)
            hash_to_splits[digest].add(sp)

    cross_split_id_leaks = {
        k: sorted(v) for k, v in id_to_splits.items() if len(v) > 1
    }
    cross_split_hash_leaks = {
        k: sorted(v) for k, v in hash_to_splits.items() if len(v) > 1
    }

    has_leakage = bool(
        cross_split_id_leaks
        or cross_split_hash_leaks
        or any(within_split_dups.values())
        or any(hash_within_split_dups.values())
        or missing_files
    )

    result = {
        "status": "FAIL_LEAKAGE_OR_DUPLICATES" if has_leakage else "PASS_CLEAN",
        "total_rows": len(rows),
        "split_counts": dict(sorted(split_counts.items())),
        "cross_split_id_overlap_count": len(cross_split_id_leaks),
        "cross_split_id_overlaps_sample": dict(list(cross_split_id_leaks.items())[:25]),
        "within_split_duplicate_id_counts": {k: len(v) for k, v in within_split_dups.items()},
        "hash_files_enabled": bool(args.hash_files),
        "missing_file_count": len(missing_files),
        "missing_files_sample": missing_files[:25],
        "cross_split_sha256_overlap_count": len(cross_split_hash_leaks),
        "cross_split_sha256_overlaps_sample": dict(list(cross_split_hash_leaks.items())[:25]),
        "within_split_duplicate_sha256_counts": {
            k: len(v) for k, v in hash_within_split_dups.items()
        },
    }
    write_output(result, args.output)
    if args.fail_on_leakage and has_leakage:
        print("Split audit detected leakage, duplicates, or missing files.", file=sys.stderr)
        sys.exit(1)


def _apply_filter(rows, filter_expr):
    if not filter_expr:
        return rows
    conds = []
    for item in filter_expr.split(","):
        item = item.strip()
        if not item:
            continue
        if "=" not in item:
            print(f"Invalid --filter clause '{item}' (expected col=val).", file=sys.stderr)
            sys.exit(1)
        k, v = item.split("=", 1)
        conds.append((k.strip(), v.strip()))
    return [r for r in rows if all(str(r.get(k, "")).strip() == v for k, v in conds)]


def _parse_optional_float(val):
    s = str(val).strip()
    if s == "" or s.lower() in {"na", "n/a", "nan", "none", "null"}:
        return None
    return float(s)


def cmd_ablation_gap(args):
    rows = _apply_filter(_load_rows(args.input), args.filter)
    method_col = args.method_col
    metric_col = args.metric_col

    by_stage = defaultdict(list)
    skipped_empty = 0
    for row in rows:
        if method_col not in row or metric_col not in row:
            print(f"Columns '{method_col}' and '{metric_col}' must exist in {args.input}.", file=sys.stderr)
            sys.exit(1)
        val = _parse_optional_float(row[metric_col])
        if val is None or math.isnan(val):
            skipped_empty += 1
            continue
        by_stage[str(row[method_col]).strip()].append(val)

    stages = [s.strip() for s in args.stages.split(",") if s.strip()]
    if len(stages) < 2:
        print("--stages must list at least two ordered baseline stages.", file=sys.stderr)
        sys.exit(1)

    stage_means = {}
    for st in stages:
        if st not in by_stage:
            print(f"Stage '{st}' not found in column '{method_col}'. Available: {sorted(by_stage)}", file=sys.stderr)
            sys.exit(1)
        vals = by_stage[st]
        stage_means[st] = sum(vals) / len(vals)

    total_delta = stage_means[stages[-1]] - stage_means[stages[0]]
    steps = []
    for a, b in zip(stages[:-1], stages[1:]):
        delta = stage_means[b] - stage_means[a]
        share = (delta / total_delta) if abs(total_delta) > 1e-12 else None
        steps.append(
            {
                "from_stage": a,
                "to_stage": b,
                "from_mean": round(stage_means[a], 6),
                "to_mean": round(stage_means[b], 6),
                "delta": round(delta, 6),
                "share_of_end_to_end_delta": round(share, 4) if share is not None else None,
            }
        )

    final_step_delta = steps[-1]["delta"]
    warnings = []
    if len(steps) >= 2 and abs(total_delta) > 1e-9:
        non_core_delta = total_delta - final_step_delta
        if abs(non_core_delta) > 0.70 * abs(total_delta) and abs(final_step_delta) < 0.30 * abs(total_delta):
            warnings.append(
                "CONFOUNDER_WARNING: Over 70% of end-to-end change occurs before the final proposed stage "
                "(e.g., readout head, feature standardization, or candidate screening). Do NOT attribute the "
                "full end-to-end gain to the final module."
            )
    if final_step_delta < 0:
        warnings.append(
            "NEGATIVE_FINAL_STEP: Proposed final stage lowers the metric relative to its immediate predecessor."
        )

    result = {
        "filter": args.filter or None,
        "skipped_empty_metric_rows": skipped_empty,
        "ordered_stages": stages,
        "stage_means": {k: round(v, 6) for k, v in stage_means.items()},
        "end_to_end_delta": round(total_delta, 6),
        "final_stage_isolated_delta": round(final_step_delta, 6),
        "step_decomposition": steps,
        "diagnostic_warnings": warnings,
    }
    write_output(result, args.output)


def _percentile(sorted_vals, q):
    if not sorted_vals:
        return None
    pos = q * (len(sorted_vals) - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return sorted_vals[lo]
    frac = pos - lo
    return sorted_vals[lo] * (1.0 - frac) + sorted_vals[hi] * frac


def cmd_paired_stats(args):
    rows = _apply_filter(_load_rows(args.input), args.filter)
    group_cols = [c.strip() for c in args.group_cols.split(",") if c.strip()] if args.group_cols else []

    grouped = defaultdict(lambda: defaultdict(dict))
    for row in rows:
        val = _parse_optional_float(row[args.metric_col])
        if val is None or math.isnan(val):
            continue
        gkey = tuple(str(row[c]).strip() for c in group_cols) if group_cols else ("ALL",)
        seed = str(row[args.seed_col]).strip()
        method = str(row[args.method_col]).strip()
        entry = {"metric": val}
        for opt_col, key in [(args.tp_col, "tp"), (args.fp_col, "fp"), (args.fn_col, "fn")]:
            if opt_col:
                entry[key] = int(float(row[opt_col]))
        grouped[gkey][seed][method] = entry

    rng = random.Random(args.seed)
    cells = []
    for gkey in sorted(grouped.keys()):
        seed_map = grouped[gkey]
        paired_seeds = sorted(
            s for s, m in seed_map.items() if args.target_method in m and args.baseline_method in m
        )
        if not paired_seeds:
            print(
                f"No paired seeds found for '{args.target_method}' vs '{args.baseline_method}' in group {gkey}.",
                file=sys.stderr,
            )
            sys.exit(1)

        t_vals = [seed_map[s][args.target_method]["metric"] for s in paired_seeds]
        b_vals = [seed_map[s][args.baseline_method]["metric"] for s in paired_seeds]
        diffs = [t - b for t, b in zip(t_vals, b_vals)]
        n_pairs = len(diffs)

        wins = sum(1 for d in diffs if d > 1e-12)
        losses = sum(1 for d in diffs if d < -1e-12)
        ties = n_pairs - wins - losses

        boot_means = []
        for _ in range(args.n_boot):
            sample = [diffs[rng.randrange(n_pairs)] for _ in range(n_pairs)]
            boot_means.append(sum(sample) / n_pairs)
        boot_means.sort()

        cell = {
            "group": dict(zip(group_cols, gkey)) if group_cols else "ALL",
            "n_paired_seeds": n_pairs,
            "target_method": args.target_method,
            "baseline_method": args.baseline_method,
            "target_mean": round(sum(t_vals) / n_pairs, 6),
            "baseline_mean": round(sum(b_vals) / n_pairs, 6),
            "paired_mean_diff": round(sum(diffs) / n_pairs, 6),
            "bootstrap_95_ci": [
                round(_percentile(boot_means, 0.025), 6),
                round(_percentile(boot_means, 0.975), 6),
            ],
            "wins": wins,
            "ties": ties,
            "losses": losses,
        }

        if args.tp_col and args.fp_col and args.fn_col:
            for label, mname in [("target", args.target_method), ("baseline", args.baseline_method)]:
                tp_sum = sum(seed_map[s][mname]["tp"] for s in paired_seeds)
                fp_sum = sum(seed_map[s][mname]["fp"] for s in paired_seeds)
                fn_sum = sum(seed_map[s][mname]["fn"] for s in paired_seeds)
                exact = sum(
                    1
                    for s in paired_seeds
                    if seed_map[s][mname]["fp"] == 0 and seed_map[s][mname]["fn"] == 0
                )
                fwer_runs = sum(1 for s in paired_seeds if seed_map[s][mname]["fp"] >= 1)
                cell[f"{label}_counts"] = {
                    "pooled_tp": tp_sum,
                    "pooled_fp": fp_sum,
                    "pooled_fn": fn_sum,
                    "exact_recovery_runs": f"{exact}/{n_pairs}",
                    "runs_with_at_least_one_fp": f"{fwer_runs}/{n_pairs}",
                }
        cells.append(cell)

    write_output(
        {
            "n_boot": args.n_boot,
            "rng_seed": args.seed,
            "cells": cells,
        },
        args.output,
    )


def main():
    parser = argparse.ArgumentParser(description="Experiment Pivot & Statistical Audit CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_split = sub.add_parser("split-audit", help="Verify split disjointness and SHA-256 deduplication")
    p_split.add_argument("--manifest", required=True, help="CSV or JSON split manifest")
    p_split.add_argument("--split-col", required=True, help="Column naming split (train/val/test)")
    p_split.add_argument("--id-or-path-col", required=True, help="Column with sample ID or file path")
    p_split.add_argument("--base-dir", default=None, help="Optional root directory for relative file paths")
    p_split.add_argument("--hash-files", action="store_true", help="Compute SHA-256 of referenced files")
    p_split.add_argument("--fail-on-leakage", action="store_true", help="Exit 1 if any overlap/dup is found")
    p_split.add_argument("--output", required=True, help="Output JSON report path")

    p_gap = sub.add_parser("ablation-gap", help="Decompose gains across ordered baseline stages")
    p_gap.add_argument("--input", required=True, help="CSV or JSON table of baseline results")
    p_gap.add_argument("--method-col", default="method", help="Method/stage column name (default: method)")
    p_gap.add_argument("--stages", required=True, help="Comma-separated ordered baseline names")
    p_gap.add_argument("--metric-col", required=True, help="Numeric metric column name")
    p_gap.add_argument("--filter", default="", help="Optional comma-separated row filter (e.g. n=1600,mechanism=additive)")
    p_gap.add_argument("--output", required=True, help="Output JSON report path")

    p_pair = sub.add_parser("paired-stats", help="Paired seed bootstrap CI and win/tie/loss audit")
    p_pair.add_argument("--input", required=True, help="CSV or JSON per-seed results file")
    p_pair.add_argument("--seed-col", required=True, help="Seed/unit column name")
    p_pair.add_argument("--method-col", required=True, help="Method column name")
    p_pair.add_argument("--metric-col", required=True, help="Primary numeric metric column")
    p_pair.add_argument("--target-method", required=True, help="Proposed method name")
    p_pair.add_argument("--baseline-method", required=True, help="Comparator method name")
    p_pair.add_argument("--group-cols", default="", help="Optional comma-separated grouping columns")
    p_pair.add_argument("--filter", default="", help="Optional comma-separated row filter")
    p_pair.add_argument("--tp-col", default="", help="Optional integer TP column")
    p_pair.add_argument("--fp-col", default="", help="Optional integer FP column")
    p_pair.add_argument("--fn-col", default="", help="Optional integer FN column")
    p_pair.add_argument("--n-boot", type=int, required=True, help="Number of bootstrap resamples (e.g. 10000)")
    p_pair.add_argument("--seed", type=int, required=True, help="Deterministic bootstrap RNG seed")
    p_pair.add_argument("--output", required=True, help="Output JSON report path")

    args = parser.parse_args()
    if args.command == "split-audit":
        cmd_split_audit(args)
    elif args.command == "ablation-gap":
        cmd_ablation_gap(args)
    elif args.command == "paired-stats":
        cmd_paired_stats(args)


if __name__ == "__main__":
    main()
