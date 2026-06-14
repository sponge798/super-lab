#!/usr/bin/env python3
"""Ping assets from a CSV file and export a Markdown report."""

from __future__ import annotations

import argparse
import csv
import logging
import platform
import subprocess
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


@dataclass
class PingResult:
    name: str
    address: str
    role: str
    platform: str
    reachable: bool
    latency_note: str
    error: str


def build_ping_command(address: str, timeout_ms: int) -> list[str]:
    if platform.system().lower() == "windows":
        return ["ping", "-n", "1", "-w", str(timeout_ms), address]
    timeout_seconds = max(1, int(timeout_ms / 1000))
    return ["ping", "-c", "1", "-W", str(timeout_seconds), address]


def ping_asset(row: dict[str, str], timeout_ms: int) -> PingResult:
    address = row.get("Address", "").strip()
    name = row.get("Name", address).strip()
    role = row.get("Role", "").strip()
    asset_platform = row.get("Platform", "").strip()

    if not address:
        return PingResult(name, address, role, asset_platform, False, "", "missing address")

    command = build_ping_command(address, timeout_ms)
    logging.debug("Running command: %s", " ".join(command))

    try:
        completed = subprocess.run(command, capture_output=True, text=True, timeout=(timeout_ms / 1000) + 2)
        reachable = completed.returncode == 0
        output = completed.stdout.strip().splitlines()
        latency_note = output[-1] if output else ""
        error = "" if reachable else (completed.stderr.strip() or "ping failed")
        return PingResult(name, address, role, asset_platform, reachable, latency_note, error)
    except subprocess.TimeoutExpired:
        return PingResult(name, address, role, asset_platform, False, "", "ping command timed out")
    except OSError as exc:
        return PingResult(name, address, role, asset_platform, False, "", str(exc))


def read_assets(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def write_markdown(results: list[PingResult], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    total = len(results)
    reachable = sum(1 for result in results if result.reachable)

    lines = [
        "# Asset Ping Report",
        "",
        f"- Generated at: {datetime.now().isoformat(timespec='seconds')}",
        f"- Total assets: {total}",
        f"- Reachable: {reachable}",
        f"- Unreachable: {total - reachable}",
        "",
        "| Name | Address | Role | Platform | Reachable | Error |",
        "| --- | --- | --- | --- | --- | --- |",
    ]

    for result in results:
        lines.append(
            f"| {result.name} | {result.address} | {result.role} | {result.platform} | "
            f"{'yes' if result.reachable else 'no'} | {result.error} |"
        )

    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ping assets from CSV and generate a Markdown report.")
    parser.add_argument("--input", default="samples/assets.csv", help="Input asset CSV path.")
    parser.add_argument("--output", default="reports/ping-report.md", help="Output Markdown report path.")
    parser.add_argument("--timeout-ms", type=int, default=1000, help="Ping timeout in milliseconds.")
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO, format="%(levelname)s %(message)s")

    input_path = Path(args.input)
    output_path = Path(args.output)
    if not input_path.exists():
        logging.error("Input file not found: %s", input_path)
        return 1

    assets = read_assets(input_path)
    results = [ping_asset(asset, args.timeout_ms) for asset in assets]
    write_markdown(results, output_path)
    logging.info("Report written to %s", output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
