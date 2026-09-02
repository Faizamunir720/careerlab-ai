"""BLS OEWS / projections CSV import into LaborMarketSnapshot.

Expected:
  data/raw/bls/oews.csv
  data/raw/bls/projections.csv

Do not run without real BLS files — importer skips if missing.
"""
from __future__ import annotations

import csv
from datetime import datetime
from typing import Any

from data_layer.ingestion.base import BaseImporter
from data_layer.repositories.data_repository import DataRepository


class BlsImporter(BaseImporter):
    source_name = "BLS"
    license_note = "U.S. BLS public data — follow BLS attribution guidelines"
    default_url = "https://www.bls.gov/oes/"

    def import_data(self, repo: DataRepository) -> dict[str, Any]:
        oews = self.raw_dir / "oews.csv"
        if not oews.exists():
            return {"status": "skipped", "missing_files": ["oews.csv"]}

        version = "latest"
        self.register_source(repo, version=version)
        inserted = 0

        with oews.open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                onet_code = row.get("O*NET-SOC Code") or row.get("SOC Code")
                if not onet_code:
                    continue
                mapping = repo.get_occupation_by_source("O*NET", onet_code)
                if not mapping:
                    continue
                occ_id = mapping.id
                median = row.get("A_MEDIAN") or row.get("Median annual wage")
                try:
                    median_int = int(float(str(median).replace(",", ""))) if median else None
                except ValueError:
                    median_int = None
                repo.add_labor_snapshot(
                    occupation_id=occ_id,
                    location="US",
                    country="US",
                    source="BLS",
                    source_id=row.get("OCC_CODE") or onet_code,
                    period=row.get("YEAR") or row.get("year"),
                    employment=_int_or_none(row.get("TOT_EMP") or row.get("Employment")),
                    median_salary=median_int,
                    currency="USD",
                    education_requirement=row.get("Education"),
                    experience_requirement=row.get("Experience"),
                    retrieved_at=datetime.utcnow(),
                )
                inserted += 1

        return {"labor_snapshots": inserted}


def _int_or_none(val):
    if val in (None, "", "*"):
        return None
    try:
        return int(float(str(val).replace(",", "")))
    except ValueError:
        return None
