#!/usr/bin/env python3
"""Generate a small operations summary report from asset and API health files."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import datetime
from pathlib import Path


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def load_api_health(path: Path) -> list[dict[str, object]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as file:
        payload = json.load(file)
    return list(payload.get("checks", []))


def generate_report(asset_csv: Path, api_health_json: Path, output_path: Path) -> None:
    assets = load_csv(asset_csv)
    api_checks = load_api_health(api_health_json)
    platform_counts = Counter(row.get("Platform", "Unknown") for row in assets)
    role_counts = Counter(row.get("Role", "Unknown") for row in assets)
    failed_api_checks = [row for row in api_checks if not bool(row.get("ok"))]

    lines = [
        "# Operations Summary Report",
        "",
        f"- Generated at: {datetime.now().isoformat(timespec='seconds')}",
        f"- Asset source: `{asset_csv}`",
        f"- API health source: `{api_health_json}`",
        "",
        "## Asset Summary",
        "",
        f"- Total assets: {len(assets)}",
    ]

    for platform, count in sorted(platform_counts.items()):
        lines.append(f"- {platform}: {count}")

    lines.extend(["", "## Role Summary", "", "| Role | Count |", "| --- | ---: |"])
    for role, count in sorted(role_counts.items()):
        lines.append(f"| {role} | {count} |")

    lines.extend(
        [
            "",
            "## API Health",
            "",
            f"- Total API checks: {len(api_checks)}",
            f"- Failed API checks: {len(failed_api_checks)}",
            "",
            "| URL | Status | Elapsed ms | Error |",
            "| --- | ---: | ---: | --- |",
        ]
    )

    for row in failed_api_checks:
        lines.append(
            f"| {row.get('url', '')} | {row.get('status', '')} | "
            f"{row.get('elapsed_ms', '')} | {row.get('error', '')} |"
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate an operations summary report.")
    parser.add_argument("--assets", default="samples/assets.csv", help="Asset CSV path.")
    parser.add_argument("--api-health", default="reports/api-health.json", help="API health JSON path.")
    parser.add_argument("--output", default="reports/ops-summary.md", help="Output Markdown report path.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    generate_report(Path(args.assets), Path(args.api_health), Path(args.output))
    print(f"Report written to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
