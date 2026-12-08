#!/usr/bin/env python3
"""Validate durable research-state and experiment-contract markdown files."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

LEGAL_STATES = {
    "FRAMING",
    "BASELINE_QUALIFICATION",
    "KILL_TEST",
    "MECHANISM_VALIDATION",
    "CONFIRMATORY_EXPERIMENT",
    "ROBUSTNESS_AND_BOUNDARY",
    "SUCCESS",
    "CLAIM_NARROWED",
    "HYPOTHESIS_REJECTED",
    "PAUSED_RESOURCE_LIMIT",
    "IMPLEMENTATION_INVALID",
    "PROTOCOL_INVALID",
    "BASELINE_FLOOR",
    "BASELINE_CEILING",
    "HYPOTHESIS_WEAKENED",
}

STATE_SECTIONS = [
    "Core Question",
    "Falsifiable Hypothesis",
    "Mechanism",
    "Expected Positive Regime",
    "Expected Negative Controls",
    "Current Stage",
    "Frozen Claims",
    "Prohibited Claims",
    "Pre-registered Gates",
    "Validated Infrastructure",
    "Evidence Ledger",
    "Current Blockers",
    "Parallel Tracks",
    "Active Experiment",
    "Next Decision",
    "Stop Conditions",
    "Provenance",
]

CONTRACT_SECTIONS = [
    "Question",
    "Hypothesis",
    "Intervention",
    "Control",
    "Experimental Unit",
    "Baseline Capability Gate",
    "Metrics",
    "Pre-registered Gate",
    "Validity Checks",
    "Expected Cases",
    "Output Path",
    "Next Actions",
]

VERDICTS = ("PASS", "FAIL", "INVALID", "UNCLEAR")
TERMINAL_STATES = (
    "SUCCESS",
    "CLAIM_NARROWED",
    "HYPOTHESIS_REJECTED",
    "PAUSED_RESOURCE_LIMIT",
)


def parse_sections(text: str) -> dict[str, str]:
    matches = list(re.finditer(r"^##\s+(.+?)\s*$", text, flags=re.MULTILINE))
    sections: dict[str, str] = {}
    for index, match in enumerate(matches):
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        sections[match.group(1).strip()] = text[start:end].strip()
    return sections


def substantive(value: str) -> bool:
    cleaned = re.sub(r"<!--.*?-->", "", value, flags=re.DOTALL).strip()
    if not cleaned:
        return False
    placeholder_tokens = {"tbd", "todo", "填入", "待填写", "placeholder", "none"}
    normalized = re.sub(r"[`*_\-:#<>\[\]()]", " ", cleaned).strip().lower()
    return normalized not in placeholder_tokens


def require_sections(
    sections: dict[str, str], required: list[str], prefix: str
) -> list[str]:
    errors: list[str] = []
    for name in required:
        if name not in sections:
            errors.append(f"{prefix} missing section: {name}")
        elif not substantive(sections[name]):
            errors.append(f"{prefix} section is empty: {name}")
    return errors


def extract_first_token(value: str) -> str:
    for raw_line in value.splitlines():
        line = raw_line.strip().strip("`*_ -")
        if line:
            return line.split()[0].strip(".,;:")
    return ""


def validate_verdict_branches(value: str, label: str) -> list[str]:
    errors: list[str] = []
    upper = value.upper()
    for verdict in VERDICTS:
        if not re.search(rf"(?m)^\s*[-*]?\s*{verdict}\s*:", upper):
            errors.append(f"{label} missing {verdict} branch")
    return errors


def evidence_output_paths(value: str) -> list[str]:
    paths: list[str] = []
    for line in value.splitlines():
        if "|" not in line:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        candidate = cells[2].strip("`")
        if candidate and candidate.lower() not in {"output path", "path"}:
            paths.append(candidate)
    return paths


def validate_state(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    sections = parse_sections(text)
    errors = require_sections(sections, STATE_SECTIONS, "state")

    if "Current Stage" in sections and substantive(sections["Current Stage"]):
        current = extract_first_token(sections["Current Stage"]).upper()
        if current not in LEGAL_STATES:
            errors.append(f"illegal Current Stage: {current}")

    if "Next Decision" in sections and substantive(sections["Next Decision"]):
        errors.extend(validate_verdict_branches(sections["Next Decision"], "state Next Decision"))

    if "Stop Conditions" in sections and substantive(sections["Stop Conditions"]):
        upper = sections["Stop Conditions"].upper()
        for terminal in TERMINAL_STATES:
            if terminal not in upper:
                errors.append(f"state Stop Conditions missing terminal outcome: {terminal}")

    if "Evidence Ledger" in sections:
        paths = evidence_output_paths(sections["Evidence Ledger"])
        duplicate_paths = sorted(path for path, count in Counter(paths).items() if count > 1)
        for duplicate in duplicate_paths:
            errors.append(f"duplicate evidence output path: {duplicate}")

    return errors


def validate_contract(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    sections = parse_sections(text)
    errors = require_sections(sections, CONTRACT_SECTIONS, "contract")

    if "Expected Cases" in sections and substantive(sections["Expected Cases"]):
        errors.extend(
            validate_verdict_branches(sections["Expected Cases"], "contract Expected Cases")
        )

    if "Output Path" in sections and substantive(sections["Output Path"]):
        output = sections["Output Path"].strip().strip("`")
        if "attempt" not in output.lower():
            errors.append("contract Output Path must identify an immutable attempt directory")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("state", type=Path, help="Path to research-state markdown")
    parser.add_argument(
        "contract", type=Path, nargs="?", help="Optional experiment-contract markdown"
    )
    args = parser.parse_args(argv)

    errors: list[str] = []
    if not args.state.exists():
        errors.append(f"state file does not exist: {args.state}")
    else:
        errors.extend(validate_state(args.state))

    if args.contract is not None:
        if not args.contract.exists():
            errors.append(f"contract file does not exist: {args.contract}")
        else:
            errors.extend(validate_contract(args.contract))

    if errors:
        print("INVALID")
        for error in errors:
            print(f"- {error}")
        return 1

    print("VALID")
    return 0


if __name__ == "__main__":
    sys.exit(main())
