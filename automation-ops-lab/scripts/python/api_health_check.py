#!/usr/bin/env python3
"""Check HTTP endpoints and export JSON health results."""

from __future__ import annotations

import argparse
import json
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path


def check_url(url: str, timeout: int) -> dict[str, object]:
    started = time.perf_counter()
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "automation-ops-lab/1.0"})
        with urllib.request.urlopen(request, timeout=timeout) as response:
            elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
            return {
                "url": url,
                "ok": 200 <= response.status < 400,
                "status": response.status,
                "elapsed_ms": elapsed_ms,
                "error": "",
            }
    except urllib.error.HTTPError as exc:
        elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
        return {"url": url, "ok": False, "status": exc.code, "elapsed_ms": elapsed_ms, "error": str(exc)}
    except Exception as exc:
        elapsed_ms = round((time.perf_counter() - started) * 1000, 2)
        return {"url": url, "ok": False, "status": None, "elapsed_ms": elapsed_ms, "error": str(exc)}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run HTTP health checks.")
    parser.add_argument("urls", nargs="+", help="URLs to check.")
    parser.add_argument("--timeout", type=int, default=5, help="HTTP timeout in seconds.")
    parser.add_argument("--output", default="reports/api-health.json", help="Output JSON path.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    results = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "checks": [check_url(url, args.timeout) for url in args.urls],
    }

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Health check results written to {output_path}")
    return 0 if all(check["ok"] for check in results["checks"]) else 2


if __name__ == "__main__":
    raise SystemExit(main())
