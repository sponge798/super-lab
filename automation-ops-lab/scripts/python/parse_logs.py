#!/usr/bin/env python3
"""Parse a text log file and summarize common severity keywords."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path


KEYWORDS = ("ERROR", "WARN", "WARNING", "FAILED", "CRITICAL", "INFO")


def parse_log(path: Path) -> Counter[str]:
    counts: Counter[str] = Counter()
    with path.open("r", encoding="utf-8", errors="replace") as file:
        for line in file:
            upper_line = line.upper()
            for keyword in KEYWORDS:
                if keyword in upper_line:
                    counts[keyword] += 1
    return counts


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Summarize severity keywords in a log file.")
    parser.add_argument("logfile", help="Path to log file.")
    parser.add_argument("--output", default="reports/log-summary.md", help="Output Markdown path.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    log_path = Path(args.logfile)
    if not log_path.exists():
        print(f"Log file not found: {log_path}")
        return 1

    counts = parse_log(log_path)
    lines = ["# Log Summary", "", f"- Source: `{log_path}`", "", "| Keyword | Count |", "| --- | ---: |"]
    for keyword in KEYWORDS:
        lines.append(f"| {keyword} | {counts[keyword]} |")

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Log summary written to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
