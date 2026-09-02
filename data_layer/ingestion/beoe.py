"""Pakistan Bureau of Emigration & Overseas Employment statistics.

Expected: data/raw/beoe/overseas_employment.csv
Stored separately as overseas-employment evidence in labor snapshot extra fields.
"""
from __future__ import annotations

import csv
from datetime import datetime
from typing import Any

from data_layer.ingestion.base import BaseImporter
from data_layer.repositories.data_repository import DataRepository


class BeoeImporter(BaseImporter):
    source_name = "BE&OE"
    raw_subdir = "beoe"
    license_note = "Pakistan BE&OE — verify publication reuse terms"
    default_url = "https://beoe.gov.pk/"

    def import_data(self, repo: DataRepository) -> dict[str, Any]:
        path = self.raw_dir / "overseas_employment.csv"
        if not path.exists():
            return {"status": "skipped", "missing_files": ["overseas_employment.csv"]}

        self.register_source(repo, version="latest")
        inserted = 0
        with path.open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                title = row.get("occupation") or row.get("profession")
                occ = repo.get_occupation_by_slug(row.get("occupation_slug", ""))
                if not occ and title:
                    matches = repo.search_occupations(title, limit=1)
                    occ = matches[0] if matches else None
                if not occ:
                    continue
                repo.add_labor_snapshot(
                    occupation_id=occ.id,
                    location=row.get("destination_country") or "overseas",
                    country="PK",
                    source="BE&OE",
                    source_id=row.get("record_id") or title,
                    period=row.get("period") or row.get("year"),
                    employment=_int(row.get("workers_deployed")),
                    retrieved_at=datetime.utcnow(),
                    extra={
                        "evidence_type": "overseas_employment",
                        "destination": row.get("destination_country"),
                        "raw": row,
                    },
                )
                inserted += 1
        return {"overseas_snapshots": inserted}


def _int(v):
    if not v:
        return None
    try:
        return int(float(str(v).replace(",", "")))
    except ValueError:
        return None
