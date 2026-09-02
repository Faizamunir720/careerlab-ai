"""O*NET tab-delimited import.

Expected raw files from https://www.onetcenter.org/database.html :
  data/raw/onet/Occupation Data.txt
  data/raw/onet/Skills.txt
  data/raw/onet/Job Zones.txt
"""
from __future__ import annotations

import csv
from typing import Any

from data_layer.ingestion.base import BaseImporter
from data_layer.normalization.text import slugify
from data_layer.repositories.data_repository import DataRepository


class OnetImporter(BaseImporter):
    source_name = "O*NET"
    raw_subdir = "onet"
    license_note = "O*NET Web Services / Database license — attribution required"
    default_url = "https://www.onetcenter.org/database.html"

    def _read_tsv(self, path):
        with path.open(encoding="utf-8", errors="replace") as f:
            return list(csv.DictReader(f, delimiter="\t"))

    def import_data(self, repo: DataRepository) -> dict[str, Any]:
        occ_file = self.raw_dir / "Occupation Data.txt"
        skills_file = self.raw_dir / "Skills.txt"
        if not occ_file.exists():
            return {"status": "skipped", "missing_files": ["Occupation Data.txt"]}

        version = "latest"
        self.register_source(repo, version=version)
        occ_map: dict[str, int] = {}

        for row in self._read_tsv(occ_file):
            code = row.get("O*NET-SOC Code") or row.get("Code")
            title = row.get("Title") or code
            if not code:
                continue
            occ = repo.upsert_occupation(
                canonical_title=title,
                slug=slugify(f"onet-{code}"),
                description=row.get("Description"),
                source_status="onet",
            )
            occ_map[code] = occ.id
            repo.map_occupation_source(
                occupation_id=occ.id,
                source="O*NET",
                source_id=code,
                source_version=version,
            )

        rel_count = 0
        if skills_file.exists():
            for row in self._read_tsv(skills_file):
                code = row.get("O*NET-SOC Code")
                skill_name = row.get("Element Name") or row.get("Skill")
                if not code or not skill_name or code not in occ_map:
                    continue
                skill = repo.upsert_skill(
                    preferred_name=skill_name,
                    slug=slugify(f"onet-skill-{skill_name}"),
                    source="O*NET",
                    source_id=f"{code}:{skill_name}",
                    version=version,
                )
                imp_raw = row.get("Importance") or row.get("Data Value")
                importance = float(imp_raw) if imp_raw not in (None, "") else None
                repo.link_occupation_skill(
                    occupation_id=occ_map[code],
                    skill_id=skill.id,
                    relationship_type="related",
                    source="O*NET",
                    importance=importance,
                    source_id=f"{code}:{skill_name}",
                    version=version,
                )
                rel_count += 1

        return {
            "occupations": len(occ_map),
            "occupation_skill_relationships": rel_count,
        }
