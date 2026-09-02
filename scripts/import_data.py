#!/usr/bin/env python3
"""Run all data importers (idempotent)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from data_layer.ingestion.migrate_legacy import ensure_legacy_migrated
from data_layer.ingestion.esco import EscoImporter
from data_layer.ingestion.onet import OnetImporter
from data_layer.ingestion.bls import BlsImporter
from data_layer.ingestion.pbs import PbsImporter
from data_layer.ingestion.beoe import BeoeImporter


def main() -> int:
    results = {"legacy": ensure_legacy_migrated()}
    for importer in (EscoImporter(), OnetImporter(), BlsImporter(), PbsImporter(), BeoeImporter()):
        results[importer.source_name] = importer.run()

    out = ROOT / "data" / "processed" / "import_results.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(results, indent=2, default=str), encoding="utf-8")
    print(json.dumps(results, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
