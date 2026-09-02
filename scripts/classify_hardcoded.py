#!/usr/bin/env python3
"""Classify hardcoded market/stat fields in legacy Python data."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

PATTERNS = {
    "salary": re.compile(r"salary|base_salary|salary_range|potential_income", re.I),
    "job_probability": re.compile(r"job_probability|prob", re.I),
    "demand": re.compile(r"demand|market_trend", re.I),
    "growth": re.compile(r"growth", re.I),
    "automation": re.compile(r"automation", re.I),
    "employment": re.compile(r"employment|tot_emp", re.I),
    "market_size": re.compile(r"market_size", re.I),
}

CLASSIFICATION = {
    "logic/data.py": "HEURISTIC",
    "side_hustle_data.py": "DEMO-ONLY",
    "logic/services.py": "DERIVED",
    "logic/prolog_engine.py": "DERIVED",
}


def scan_file(path: Path) -> list[dict]:
    hits = []
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return hits
    rel = str(path.relative_to(ROOT))
    classification = CLASSIFICATION.get(rel, "UNKNOWN")
    for i, line in enumerate(text.splitlines(), 1):
        for kind, pat in PATTERNS.items():
            if pat.search(line):
                hits.append(
                    {
                        "file": rel,
                        "line": i,
                        "field_kind": kind,
                        "classification": classification,
                        "snippet": line.strip()[:120],
                    }
                )
    return hits


def main() -> int:
    targets = [
        ROOT / "logic" / "data.py",
        ROOT / "logic" / "services.py",
        ROOT / "logic" / "prolog_engine.py",
        ROOT / "side_hustle_data.py",
        ROOT / "side_hustle_engine.py",
    ]
    findings = []
    for path in targets:
        findings.extend(scan_file(path))

    summary = {}
    for f in findings:
        summary.setdefault(f["classification"], 0)
        summary[f["classification"]] += 1

    out = {
        "findings_count": len(findings),
        "by_classification": summary,
        "findings": findings[:200],
    }
    dest = ROOT / "data" / "processed" / "hardcoded_market_audit.json"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps({"findings_count": len(findings), "by_classification": summary}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
