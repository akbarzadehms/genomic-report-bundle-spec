#!/usr/bin/env python3
"""
Validate a minimal genomic report data bundle.

Created by: Mahdi Akbarzadeh
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import Dict, List, Tuple


REQUIRED_FILES: Dict[str, List[str]] = {
    "manifest/customer_input_manifest.tsv": [
        "bundle_id",
        "created_by",
        "created_date",
        "input_data_type",
        "declared_genome_build",
        "sample_data_policy",
    ],
    "qc/qc_status.tsv": [
        "check_id",
        "check_name",
        "status",
        "interpretation",
    ],
    "harmonization/harmonization_status.tsv": [
        "check_id",
        "check_name",
        "status",
        "interpretation",
    ],
    "module_status/module_status_table.tsv": [
        "module_id",
        "module_name",
        "status",
        "reportable",
        "reason",
    ],
    "uncertainty/uncertainty_block.tsv": [
        "uncertainty_id",
        "domain",
        "severity",
        "statement",
    ],
    "limitations/limitations_block.tsv": [
        "limitation_id",
        "domain",
        "statement",
    ],
    "render_decision/render_decision.tsv": [
        "decision_id",
        "render_allowed",
        "render_mode",
        "overall_status",
        "reason",
    ],
}

VALID_STATUSES = {"PASS", "WARN", "SKIP", "FAIL", "BLOCK"}
VALID_RENDER_MODES = {"FULL", "LIMITED", "TECHNICAL_ONLY", "BLOCKED"}


def read_tsv_header(path: Path) -> List[str]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        return next(reader, [])


def read_tsv_rows(path: Path) -> List[dict]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        return list(reader)


def validate_file_exists(bundle: Path, relative_path: str) -> Tuple[str, str, str]:
    path = bundle / relative_path
    if path.exists():
        return relative_path, "PASS", "Required file exists."
    return relative_path, "FAIL", "Required file is missing."


def validate_required_columns(bundle: Path, relative_path: str, required_columns: List[str]) -> Tuple[str, str, str]:
    path = bundle / relative_path
    if not path.exists():
        return relative_path, "FAIL", "Column check skipped because file is missing."

    header = read_tsv_header(path)
    missing = [column for column in required_columns if column not in header]
    if missing:
        return relative_path, "FAIL", f"Missing required columns: {', '.join(missing)}"
    return relative_path, "PASS", "All required columns are present."


def validate_status_values(bundle: Path, relative_path: str) -> List[Tuple[str, str, str]]:
    path = bundle / relative_path
    if not path.exists():
        return [(relative_path, "FAIL", "Status validation skipped because file is missing.")]

    rows = read_tsv_rows(path)
    results: List[Tuple[str, str, str]] = []

    if rows and "status" in rows[0].keys():
        invalid = sorted({row.get("status", "") for row in rows if row.get("status", "") not in VALID_STATUSES})
        if invalid:
            results.append((relative_path, "FAIL", f"Invalid status values: {', '.join(invalid)}"))
        else:
            results.append((relative_path, "PASS", "All status values are valid."))

    if relative_path == "render_decision/render_decision.tsv":
        invalid_modes = sorted({row.get("render_mode", "") for row in rows if row.get("render_mode", "") not in VALID_RENDER_MODES})
        if invalid_modes:
            results.append((relative_path, "FAIL", f"Invalid render modes: {', '.join(invalid_modes)}"))
        else:
            results.append((relative_path, "PASS", "All render modes are valid."))

    return results


def validate_bundle(bundle: Path) -> List[Tuple[str, str, str]]:
    results: List[Tuple[str, str, str]] = []

    for relative_path, required_columns in REQUIRED_FILES.items():
        results.append(validate_file_exists(bundle, relative_path))
        results.append(validate_required_columns(bundle, relative_path, required_columns))
        results.extend(validate_status_values(bundle, relative_path))

    return results


def write_report(results: List[Tuple[str, str, str]], out_path: Path) -> str:
    out_path.parent.mkdir(parents=True, exist_ok=True)

    has_fail = any(status == "FAIL" for _, status, _ in results)
    has_block = any(status == "BLOCK" for _, status, _ in results)
    overall = "PASS"
    if has_block:
        overall = "BLOCK"
    elif has_fail:
        overall = "FAIL"

    with out_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(["check_target", "status", "message"])
        writer.writerows(results)
        writer.writerow(["OVERALL", overall, f"Overall status: {overall}"])

    return overall


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Validate a minimal genomic report data bundle."
    )
    parser.add_argument(
        "--bundle",
        required=True,
        help="Path to the report_data_bundle directory.",
    )
    parser.add_argument(
        "--out",
        required=True,
        help="Path to the output validation TSV report.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    bundle = Path(args.bundle).resolve()
    out_path = Path(args.out).resolve()

    if not bundle.exists() or not bundle.is_dir():
        raise SystemExit(f"Bundle directory does not exist: {bundle}")

    results = validate_bundle(bundle)
    overall = write_report(results, out_path)

    print("Created by: Mahdi Akbarzadeh")
    print(f"Validation report: {out_path}")
    print(f"Overall status: {overall}")


if __name__ == "__main__":
    main()
