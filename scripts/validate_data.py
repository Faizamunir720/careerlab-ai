#!/usr/bin/env python3
"""Validate canonical dataset before use."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from data_layer.validation import validate_dataset


def main() -> int:
    report = validate_dataset()
    out = ROOT / "data" / "processed" / "validation_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print("Validation summary:")
    print(json.dumps(report["summary"], indent=2))
    if report["issues"]:
        print("\nIssues:")
        for issue in report["issues"]:
            print(f"  - {issue}")
        return 1
    print("\nOK — no blocking issues.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
