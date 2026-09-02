"""Pakistan Bureau of Statistics Labour Force Survey snapshots.

Expected: data/raw/pbs/lfs_*.csv (structure varies by publication year).
Importer stores rows linked via manual occupation mapping file when available:
  data/mappings/pbs_occupation_map.csv  (pbs_label,occupation_slug)
"""
from __future__ import annotations

import csv
from datetime import datetime
from pathlib import Path
from typing import Any

from data_layer.ingestion.base import BaseImporter, RAW_ROOT
from data_layer.repositories.data_repository import DataRepository


class PbsImporter(BaseImporter):
    source_name = "PBS"
    license_note = "Pakistan Bureau of Statistics — verify terms for reuse"
    default_url = "https://www.pbs.gov.pk/"

    def import_data(self, repo: DataRepository) -> dict[str, Any]:
        files = list(self.raw_dir.glob("lfs_*.csv"))
        if not files:
            return {"status": "skipped", "missing_files": ["lfs_*.csv"]}

        map_file = RAW_ROOT.parent / "mappings" / "pbs_occupation_map.csv"
        mapping = {}
        if map_file.exists():
            with map_file.open(encoding="utf-8") as f:
                for row in csv.DictReader(f):
                    mapping[row["pbs_label"].strip().lower()] = row["occupation_slug"].strip()

        self.register_source(repo, version="latest")
        inserted = 0
        for path in files:
            with path.open(encoding="utf-8") as f:
                for row in csv.DictReader(f):
                    label = (row.get("occupation") or row.get("Occupation") or "").strip()
                    occ = repo.get_occupation_by_slug(mapping.get(label.lower(), ""))
                    if not occ:
                        continue
                    repo.add_labor_snapshot(
                        occupation_id=occ.id,
                        location="PK",
                        country="PK",
                        source="PBS",
                        source_id=label,
                        period=row.get("period") or row.get("year"),
                        employment=_int(row.get("employment")),
                        median_salary=_int(row.get("median_salary")),
                        currency=row.get("currency") or "PKR",
                        retrieved_at=datetime.utcnow(),
                        extra={"survey_file": path.name},
                    )
                    inserted += 1
        return {"labor_snapshots": inserted}


def _int(v):
    if not v:
        return None
    try:
        return int(float(str(v).replace(",", "")))
    except ValueError:
        return None
