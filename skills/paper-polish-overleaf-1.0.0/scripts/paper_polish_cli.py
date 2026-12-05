#!/usr/bin/env python3
"""CLI utilities for paper-polish-overleaf.

Subcommands:
- jargon-scan : Scans .tex files for engineering slang, stage-numbering mismatches,
                inconsistent 4-digit commas, and unguarded math in headings.
- bib-lint    : Checks .bib / .tex citation consistency and duplicate parenthetical venue years.
- log-audit   : Classifies TeX .log errors and warnings with exact 1-line fixes.
- pdf-audit   : (Requires pymupdf: run via `uv run --with pymupdf`) Audits page count,
                embedded fonts, margin/gutter bounding boxes, floats, and renders PNGs.
- overleaf-pack: Compares against baseline/previous Overleaf .zip, updates SHA-256 manifest,
                builds and validates Full + Incremental Overleaf .zip packages.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import zipfile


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


def _iter_tex_files(tex_dir):
    out = []
    for root, _, files in os.walk(tex_dir):
        for fn in sorted(files):
            if fn.lower().endswith(".tex"):
                out.append(os.path.join(root, fn))
    return sorted(out)


def _strip_tex_comment(line):
    # Remove unescaped % comments
    return re.sub(r"(?<!\\)%.*$", "", line)


DEFAULT_JARGON_RULES = [
    ("systems_front_end", r"\bfront[- ]ends?\b", "Replace with 'causal ordering step' or 'order estimator'."),
    ("systems_back_end", r"\bback[- ]ends?\b", "Replace with 'held-out test', 'screening rule', or 'estimator'."),
    ("ambiguous_stack", r"\boriginal stack\b", "Replace with 'baseline test cascade' and state its components once."),
    ("slogan_rescue", r"\brank-not-veto\b", "Replace with descriptive 'boundary candidate retention'."),
    ("lab_bank_slang", r"\b(?:identifiable|fresh|proposal|null|factorial)\s+bank\b", "Use 'benchmark', 'independent test graphs', or 'null suite'."),
    ("lab_lanes_slang", r"\bthree lanes\b", "Use 'three model families' or 'three benchmark regimes'."),
    ("audit_legalese", r"\bprotocol-frozen\b", "State simply: 'with fixed hyperparameters and random seeds'."),
    ("shadow_bundle_slang", r"\b(?:shadow runs|native bundle)\b", "Use 'uncapped ablation runs' or 'default configuration'."),
    ("leaked_sweep_arrow", r"\b\d{2}\s*(?:->|\\to)\s*\d{2}\b", "Remove raw internal experiment/sweep IDs; describe algorithmic changes in words."),
]


def cmd_jargon_scan(args):
    if not os.path.isdir(args.tex_dir):
        print(f"Directory not found: {args.tex_dir}", file=sys.stderr)
        sys.exit(1)

    rules = list(DEFAULT_JARGON_RULES)
    if args.extra_patterns:
        with open(args.extra_patterns, "r", encoding="utf-8") as f:
            extra = json.load(f)
        for item in extra:
            rules.append((item["name"], item["pattern"], item.get("suggestion", "")))

    tex_files = _iter_tex_files(args.tex_dir)
    findings = {name: {"suggestion": sug, "total_hits": 0, "samples": []} for name, _, sug in rules}
    heading_math_hits = []
    title_linebreak_hits = []
    roman_stages = set()
    arabic_stages = set()
    comma_4digit_hits = []
    plain_4digit_hits = []

    for fp in tex_files:
        rel = os.path.relpath(fp, args.tex_dir).replace("\\", "/")
        with open(fp, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()

        for lineno, raw_line in enumerate(lines, 1):
            line = _strip_tex_comment(raw_line)
            if not line.strip():
                continue

            for name, pat, _ in rules:
                for m in re.finditer(pat, line, flags=re.IGNORECASE):
                    findings[name]["total_hits"] += 1
                    if len(findings[name]["samples"]) < args.max_hits_per_rule:
                        findings[name]["samples"].append(
                            {"file": rel, "line": lineno, "match": m.group(0), "snippet": line.strip()[:120]}
                        )

            # Check raw math in \section / \subsection headings without \texorpdfstring
            for hm in re.finditer(r"\\(?:sub)*section\*?\{[^\n]+\}", line):
                s = hm.group(0)
                if "$" in s and "texorpdfstring" not in s:
                    heading_math_hits.append({"file": rel, "line": lineno, "heading": s})

            # Check \title{...\\...} without \texorpdfstring
            if "\\title{" in line and "\\\\" in line and "texorpdfstring" not in line:
                title_linebreak_hits.append({"file": rel, "line": lineno, "snippet": line.strip()[:120]})

            for rm in re.finditer(r"\bStage(?:~|\s+)(I{1,3}|IV)\b", line):
                roman_stages.add(f"{rel}:{lineno}:{rm.group(0)}")
            for am in re.finditer(r"\bStage(?:~|\s+)([1-9])\b", line):
                arabic_stages.add(f"{rel}:{lineno}:{am.group(0)}")

            for cm in re.finditer(r"(?<!\d)\d(?:\{,\}|,)\d{3}(?!\d)", line):
                if len(comma_4digit_hits) < args.max_hits_per_rule:
                    comma_4digit_hits.append({"file": rel, "line": lineno, "value": cm.group(0)})
            for pm in re.finditer(r"(?<![\d.,])(?:1\d{3}|2\d{3}|3\d{3}|4\d{3}|5\d{3}|8\d{3})(?![\d])", line):
                val = int(pm.group(0))
                if not (1950 <= val <= 2035) and len(plain_4digit_hits) < args.max_hits_per_rule:
                    plain_4digit_hits.append({"file": rel, "line": lineno, "value": pm.group(0)})

    active_findings = {k: v for k, v in findings.items() if v["total_hits"] > 0}
    stage_numbering_conflict = bool(roman_stages and arabic_stages)

    report = {
        "scanned_tex_files": len(tex_files),
        "total_jargon_hits": sum(v["total_hits"] for v in active_findings.values()),
        "jargon_findings": active_findings,
        "unguarded_math_in_headings": heading_math_hits,
        "unguarded_linebreak_in_title": title_linebreak_hits,
        "stage_numbering_conflict": {
            "conflict_detected": stage_numbering_conflict,
            "roman_stage_samples": sorted(roman_stages)[:15],
            "arabic_stage_samples": sorted(arabic_stages)[:15],
            "remedy": "Unify pipeline steps to 'Steps 1--4' across figures, algorithm box, and text." if stage_numbering_conflict else "OK",
        },
        "four_digit_number_style": {
            "comma_4digit_samples": comma_4digit_hits,
            "plain_4digit_samples": plain_4digit_hits,
        },
    }
    write_output(report, args.output)


def cmd_bib_lint(args):
    if not os.path.exists(args.bib_file):
        print(f"Bib file not found: {args.bib_file}", file=sys.stderr)
        sys.exit(1)

    bib_txt = open(args.bib_file, "r", encoding="utf-8", errors="replace").read()
    bib_keys = re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", bib_txt)
    dup_bib_keys = sorted({k for k in bib_keys if bib_keys.count(k) > 1})
    bib_key_set = set(bib_keys)

    cited_keys = set()
    for fp in _iter_tex_files(args.tex_dir):
        txt = "\n".join(_strip_tex_comment(l) for l in open(fp, encoding="utf-8", errors="replace"))
        for m in re.finditer(r"\\cite\w*(?:\[[^\]]*\])*\{([^}]+)\}", txt):
            for k in m.group(1).split(","):
                if k.strip():
                    cited_keys.add(k.strip())

    missing_in_bib = sorted(cited_keys - bib_key_set)
    uncited_in_tex = sorted(bib_key_set - cited_keys)

    dup_venue_years = []
    preprint_redundancies = []
    for em in re.finditer(r"@\w+\s*\{\s*([^,\s]+)\s*,[\s\S]*?\n\}", bib_txt):
        key = em.group(1)
        block = em.group(0)
        ym = re.search(r"year\s*=\s*[\{\"']?(20\d\d|19\d\d)", block, flags=re.IGNORECASE)
        bm = re.search(r"booktitle\s*=\s*\{([^\n]+)\}", block, flags=re.IGNORECASE)
        if ym and bm and re.search(r"\([A-Za-z0-9-]+\s+" + re.escape(ym.group(1)) + r"\)", bm.group(1)):
            dup_venue_years.append({"key": key, "booktitle": bm.group(1), "year": ym.group(1)})
        if re.search(r"note\s*=\s*\{Preprint,\s*arXiv:", block, flags=re.IGNORECASE):
            preprint_redundancies.append(key)

    fixed_in_place = False
    if args.fix_in_place and (dup_venue_years or preprint_redundancies):
        new_txt = re.sub(r"\(([A-Za-z0-9-]+)\s+(?:19|20)\d\d\)", r"(\1)", bib_txt)
        new_txt = re.sub(r"note\s*=\s*\{Preprint,\s*(arXiv:[^}]+)\}", r"note={\1}", new_txt, flags=re.IGNORECASE)
        if new_txt != bib_txt:
            with open(args.bib_file, "w", encoding="utf-8", newline="\n") as f:
                f.write(new_txt)
            fixed_in_place = True

    write_output(
        {
            "bib_entry_count": len(bib_keys),
            "cited_key_count": len(cited_keys),
            "duplicate_bib_keys": dup_bib_keys,
            "missing_citations_in_bib": missing_in_bib,
            "uncited_entries_in_bib": uncited_in_tex,
            "duplicate_parenthetical_venue_years": dup_venue_years,
            "redundant_preprint_arxiv_notes": preprint_redundancies,
            "fixed_in_place": fixed_in_place,
            "note": "Always run the 'reference-audit' skill alongside bib-lint to verify real-world existence and metadata accuracy.",
        },
        args.output,
    )
    if missing_in_bib or dup_bib_keys:
        sys.exit(1)


def cmd_log_audit(args):
    if not os.path.exists(args.log_file):
        print(f"Log file not found: {args.log_file}", file=sys.stderr)
        sys.exit(1)

    txt = open(args.log_file, "r", encoding="utf-8", errors="replace").read()
    errors = re.findall(r"^! [^\n]+", txt, flags=re.MULTILINE)
    overfull = re.findall(r"Overfull \\hbox \([^\n]+", txt)
    cm_font_sub = re.findall(r"LaTeX Font Warning: Font shape `(?:OT1|OML|OMS)/[^\n]+", txt)
    other_font_warn = [
        w for w in re.findall(r"LaTeX Font Warning: [^\n]+", txt) if w not in cm_font_sub
    ]
    hyperref_warn = re.findall(r"Package hyperref Warning: [^\n]+", txt)
    pdf_ver_warn = re.findall(r"PDF inclusion: found PDF version [^\n]+", txt)
    unused_opt = re.findall(r"LaTeX Warning: Unused global option\(s\):[\s\S]{0,60}", txt)
    undef_refs = re.findall(r"LaTeX Warning: (?:Reference|Citation) [^\n]+ undefined[^\n]*", txt)

    remedies = []
    if cm_font_sub:
        remedies.append("Add '\\RequirePackage{fix-cm}' on line 1 of main.tex to eliminate sub-5pt CM math font substitution warnings.")
    if pdf_ver_warn:
        remedies.append("Add '\\ifPDFTeX\\pdfminorversion=7\\fi' before \\documentclass to allow PDF 1.7 figure inclusions.")
    if hyperref_warn:
        remedies.append("Wrap math or linebreaks in \\title / \\section / \\subsection with \\texorpdfstring{<tex>}{<plain>}.")
    if unused_opt:
        remedies.append("Replace unused class option (e.g. 'lettersize' -> 'letterpaper' in IEEEtran V1.8b).")
    if overfull:
        remedies.append("Fix all Overfull \\hbox warnings (tighten \\tabcolsep, split display equations, or add explicit TikZ text width).")
    if undef_refs:
        remedies.append("Resolve all undefined references/citations before packaging.")

    total_issues = (
        len(errors)
        + len(overfull)
        + len(cm_font_sub)
        + len(other_font_warn)
        + len(hyperref_warn)
        + len(pdf_ver_warn)
        + len(unused_opt)
        + len(undef_refs)
    )
    write_output(
        {
            "status": "PASS_ZERO_WARNINGS" if total_issues == 0 else "NEEDS_ATTENTION",
            "tex_errors": errors,
            "overfull_hbox": overfull,
            "cm_sub5pt_font_warnings_count": len(cm_font_sub),
            "other_font_warnings": other_font_warn,
            "hyperref_warnings": hyperref_warn,
            "pdf_version_warnings_count": len(pdf_ver_warn),
            "unused_global_options": [u.strip() for u in unused_opt],
            "undefined_refs_or_citations": undef_refs,
            "recommended_fixes": remedies,
        },
        args.output,
    )


def cmd_pdf_audit(args):
    try:
        import pymupdf
    except ImportError:
        print(
            "pymupdf is required for pdf-audit. Run via: uv run --with pymupdf scripts/paper_polish_cli.py pdf-audit ...",
            file=sys.stderr,
        )
        sys.exit(1)

    if not os.path.exists(args.pdf):
        print(f"PDF not found: {args.pdf}", file=sys.stderr)
        sys.exit(1)

    doc = pymupdf.open(args.pdf)
    os.makedirs(args.render_dir, exist_ok=True)

    fonts = sorted({f[3] for p in doc for f in p.get_fonts()})
    margin_breaches = []
    gutter_breaches = []
    question_marks = []
    floats_by_page = {}

    for pno, page in enumerate(doc, 1):
        txt = page.get_text("text")
        if "??" in txt:
            question_marks.append(pno)
        caps = re.findall(r"(?:Fig\.\s*\d+\.|TABLE\s+\d+|Algorithm\s+\d+|REFERENCES)", txt)
        if caps:
            floats_by_page[f"P{pno:02d}"] = caps

        tblocks = [b for b in page.get_text("dict")["blocks"] if b["type"] == 0]
        # Identify full-width top spanning zone (title block, figure*, table*) via wide text/caption blocks
        spanning_bottom = 36.0
        if pno == 1:
            spanning_bottom = 240.0
        for b in tblocks:
            bx0, by0, bx1, by1 = b["bbox"]
            if by0 > 36.0 and bx0 < 235.0 and bx1 > 375.0 and by1 < page.rect.height * 0.78:
                spanning_bottom = max(spanning_bottom, by1 + 6.0)

        for b in tblocks:
            for line in b["lines"]:
                x0, y0, x1, y1 = line["bbox"]
                s = "".join(sp["text"] for sp in line["spans"]).strip()
                if not s:
                    continue
                in_spanning_zone = (y0 <= spanning_bottom) or (x0 < 250.0 and x1 > 360.0)
                if x1 > args.right_max or x0 < args.left_min:
                    margin_breaches.append(
                        {"page": pno, "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)], "text": s[:90]}
                    )
                elif (not in_spanning_zone) and (x0 < args.col1_max and args.col1_max + 2.0 < x1 < 355.0):
                    gutter_breaches.append(
                        {"page": pno, "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)], "text": s[:90]}
                    )

    if args.pages.strip().lower() == "all":
        target_pages = list(range(1, len(doc) + 1))
    else:
        target_pages = [int(x.strip()) for x in args.pages.split(",") if x.strip()]

    rendered_files = []
    for pno in target_pages:
        if 1 <= pno <= len(doc):
            out_png = os.path.join(args.render_dir, f"page_{pno:02d}.png")
            doc[pno - 1].get_pixmap(dpi=args.dpi).save(out_png)
            rendered_files.append(out_png)

    last_blocks = doc[-1].get_text("blocks") if len(doc) > 0 else []
    last_fill = (max((b[3] for b in last_blocks), default=0.0) / doc[-1].rect.height) if len(doc) > 0 else 0.0

    has_breach = bool(margin_breaches or gutter_breaches or question_marks)
    write_output(
        {
            "status": "FAIL_LAYOUT_BREACH" if has_breach else "PASS_GEOMETRY",
            "page_count": len(doc),
            "page_size_pt": [round(doc[0].rect.width, 1), round(doc[0].rect.height, 1)] if len(doc) else [],
            "pdf_producer": doc.metadata.get("producer", ""),
            "last_page_vertical_fill_ratio": round(last_fill, 3),
            "embedded_fonts": fonts,
            "floats_by_page": floats_by_page,
            "double_question_mark_pages": question_marks,
            "margin_breaches": margin_breaches,
            "column_gutter_breaches": gutter_breaches,
            "rendered_png_files": rendered_files,
            "reminder": "Visually inspect all rendered figure and table pages with read_file to verify zero TikZ box overlaps.",
        },
        args.output,
    )


SKIP_BUILD_EXTS = {".aux", ".log", ".out", ".bbl", ".blg", ".fls", ".fdb_latexmk", ".synctex.gz"}


def _iter_clean_files(proj_dir, root_pdf_names):
    out = []
    for root, _, files in os.walk(proj_dir):
        for fn in sorted(files):
            rel = os.path.relpath(os.path.join(root, fn), proj_dir).replace("\\", "/")
            ext = os.path.splitext(fn)[1].lower()
            if rel in root_pdf_names or ext in SKIP_BUILD_EXTS or fn.endswith(".synctex.gz"):
                continue
            out.append(rel)
    return sorted(out)


def _read_zip_hashes(zp):
    hashes = {}
    if zp and os.path.exists(zp):
        with zipfile.ZipFile(zp, "r") as zf:
            for name in zf.namelist():
                if not name.endswith("/"):
                    hashes[name] = hashlib.sha256(zf.read(name)).hexdigest()
    return hashes


def _build_verified_zip(src_dir, rel_files, zip_path):
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel in rel_files:
            zf.write(os.path.join(src_dir, rel.replace("/", os.sep)), rel)
    with zipfile.ZipFile(zip_path, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            raise RuntimeError(f"Corrupted member {bad} in {zip_path}")


def cmd_overleaf_pack(args):
    if not os.path.isdir(args.main_dir):
        print(f"Main directory not found: {args.main_dir}", file=sys.stderr)
        sys.exit(1)
    os.makedirs(args.out_dir, exist_ok=True)

    # Update SOURCE_MANIFEST.json SHA-256 digests if present
    manifest_path = os.path.join(args.main_dir, "SOURCE_MANIFEST.json")
    if os.path.exists(manifest_path):
        mf = json.load(open(manifest_path, "r", encoding="utf-8"))
        if isinstance(mf, dict) and isinstance(mf.get("files"), dict):
            for rel_p in list(mf["files"].keys()):
                fp = os.path.join(args.main_dir, rel_p.replace("/", os.sep))
                if os.path.exists(fp):
                    digest = hashlib.sha256(open(fp, "rb").read()).hexdigest()
                    if isinstance(mf["files"][rel_p], dict) and "sha256" in mf["files"][rel_p]:
                        mf["files"][rel_p]["sha256"] = digest
                    elif isinstance(mf["files"][rel_p], str):
                        mf["files"][rel_p] = digest
            with open(manifest_path, "w", encoding="utf-8", newline="\n") as f:
                json.dump(mf, f, indent=2, ensure_ascii=False)

    main_files = _iter_clean_files(args.main_dir, {"main.pdf", "output.pdf"})
    full_main_zip = os.path.join(args.out_dir, f"Overleaf_Full_{args.version_tag}.zip")
    _build_verified_zip(args.main_dir, main_files, full_main_zip)

    supp_zip = None
    supp_count = 0
    if args.supp_dir and os.path.isdir(args.supp_dir):
        supp_files = _iter_clean_files(args.supp_dir, {"supplement.pdf", "output.pdf"})
        supp_count = len(supp_files)
        supp_zip = os.path.join(args.out_dir, f"Supplement_Overleaf_Full_{args.version_tag}.zip")
        _build_verified_zip(args.supp_dir, supp_files, supp_zip)

    def make_delta(ref_zip, label):
        if not ref_zip or not os.path.exists(ref_zip):
            return None
        ref_hashes = _read_zip_hashes(ref_zip)
        missing_from_current = sorted(set(ref_hashes.keys()) - set(main_files))
        changed = []
        for rel in main_files:
            fp = os.path.join(args.main_dir, rel.replace("/", os.sep))
            h = hashlib.sha256(open(fp, "rb").read()).hexdigest()
            if ref_hashes.get(rel) != h:
                changed.append({"file": rel, "status": "NEW" if rel not in ref_hashes else "MODIFIED"})

        delta_zip = os.path.join(args.out_dir, f"Overleaf_Update_From_{label}_to_{args.version_tag}.zip")
        delta_folder = os.path.join(args.out_dir, f"update_files_from_{label}")
        if os.path.exists(delta_folder):
            shutil.rmtree(delta_folder)
        os.makedirs(delta_folder, exist_ok=True)
        for item in changed:
            rel = item["file"]
            sp = os.path.join(args.main_dir, rel.replace("/", os.sep))
            dp = os.path.join(delta_folder, rel.replace("/", os.sep))
            os.makedirs(os.path.dirname(dp), exist_ok=True)
            shutil.copy2(sp, dp)
        _build_verified_zip(args.main_dir, [c["file"] for c in changed], delta_zip)
        return {
            "reference_zip": ref_zip,
            "delta_zip": delta_zip,
            "unpacked_dir": delta_folder,
            "changed_count": len(changed),
            "changed_files": changed,
            "deleted_collaborator_files_warning": missing_from_current,
        }

    baseline_delta = make_delta(args.baseline_zip, "baseline")
    prev_delta = make_delta(args.prev_zip, "prev")

    deleted_warn = (baseline_delta or {}).get("deleted_collaborator_files_warning", [])
    write_output(
        {
            "version_tag": args.version_tag,
            "full_main_zip": full_main_zip,
            "main_file_count": len(main_files),
            "full_supplement_zip": supp_zip,
            "supplement_file_count": supp_count,
            "delta_from_baseline": baseline_delta,
            "delta_from_prev": prev_delta,
            "zip_integrity_verified": True,
        },
        args.output,
    )
    if deleted_warn and not args.allow_deleted_baseline_files:
        print(
            f"Safety check failed: baseline files missing in main_dir: {deleted_warn}. "
            "Verify collaborator files were not accidentally dropped (or pass --allow-deleted-baseline-files).",
            file=sys.stderr,
        )
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Manuscript Polish & Overleaf QA/Packaging CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_jar = sub.add_parser("jargon-scan", help="Scan .tex files for engineering slang and heading/stage issues")
    p_jar.add_argument("--tex-dir", required=True, help="Root directory containing .tex files")
    p_jar.add_argument("--max-hits-per-rule", type=int, required=True, help="Max sample matches recorded per rule")
    p_jar.add_argument("--extra-patterns", default="", help="Optional JSON file of extra regex rules")
    p_jar.add_argument("--output", required=True, help="Output JSON report path")

    p_bib = sub.add_parser("bib-lint", help="Lint .bib keys and duplicate parenthetical conference years")
    p_bib.add_argument("--tex-dir", required=True, help="Directory of .tex files citing the .bib")
    p_bib.add_argument("--bib-file", required=True, help="Path to .bib file")
    p_bib.add_argument("--fix-in-place", action="store_true", help="Normalize duplicate parenthetical venue years")
    p_bib.add_argument("--output", required=True, help="Output JSON report path")

    p_log = sub.add_parser("log-audit", help="Classify TeX .log errors and warnings with exact fixes")
    p_log.add_argument("--log-file", required=True, help="Path to TeX .log file")
    p_log.add_argument("--output", required=True, help="Output JSON report path")

    p_pdf = sub.add_parser("pdf-audit", help="Audit PDF margins/gutters/fonts and render PNG inspection sheets")
    p_pdf.add_argument("--pdf", required=True, help="Compiled PDF file path")
    p_pdf.add_argument("--render-dir", required=True, help="Directory to write rendered page PNGs")
    p_pdf.add_argument("--dpi", type=int, required=True, help="Render resolution in DPI (e.g. 200 or 250)")
    p_pdf.add_argument("--pages", required=True, help="'all' or comma-separated 1-based page numbers")
    p_pdf.add_argument("--left-min", type=float, default=32.0, help="Minimum allowed left x0 in pt (default: 32.0)")
    p_pdf.add_argument("--right-max", type=float, default=579.5, help="Maximum allowed right x1 in pt (default: 579.5)")
    p_pdf.add_argument("--col1-max", type=float, default=299.5, help="Left-column right boundary in pt (default: 299.5)")
    p_pdf.add_argument("--output", required=True, help="Output JSON report path")

    p_pack = sub.add_parser("overleaf-pack", help="Verify collaborator merge and build Full + Delta Overleaf zips")
    p_pack.add_argument("--main-dir", required=True, help="Main LaTeX project directory")
    p_pack.add_argument("--supp-dir", default="", help="Optional Supplement LaTeX directory")
    p_pack.add_argument("--baseline-zip", default="", help="Optional collaborator baseline Overleaf .zip")
    p_pack.add_argument("--prev-zip", default="", help="Optional previous Full Overleaf .zip")
    p_pack.add_argument("--out-dir", required=True, help="Output directory for .zip archives")
    p_pack.add_argument("--version-tag", required=True, help="Version label (e.g. v129)")
    p_pack.add_argument("--allow-deleted-baseline-files", action="store_true", help="Allow intentional file removals")
    p_pack.add_argument("--output", required=True, help="Output JSON manifest path")

    args = parser.parse_args()
    if args.command == "jargon-scan":
        cmd_jargon_scan(args)
    elif args.command == "bib-lint":
        cmd_bib_lint(args)
    elif args.command == "log-audit":
        cmd_log_audit(args)
    elif args.command == "pdf-audit":
        cmd_pdf_audit(args)
    elif args.command == "overleaf-pack":
        cmd_overleaf_pack(args)


if __name__ == "__main__":
    main()
