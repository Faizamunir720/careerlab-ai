"""ESCO CSV/RDF import (idempotent upserts).

Expected raw layout (download from https://esco.ec.europa.eu/en/use-esco/download):
  data/raw/esco/skills_en.csv
  data/raw/esco/occupations_en.csv
  data/raw/esco/occupationSkillRelations_en.csv
"""
from __future__ import annotations

import csv
from pathlib import Path
from typing import Any

from data_layer.ingestion.base import BaseImporter
from data_layer.normalization.text import slugify
from data_layer.repositories.data_repository import DataRepository


class EscoImporter(BaseImporter):
    source_name = "ESCO"
    license_note = "ESCO API/Terms — verify reuse for your deployment"
    default_url = "https://esco.ec.europa.eu/en/use-esco/download"

    def import_data(self, repo: DataRepository) -> dict[str, Any]:
        skills_file = self.raw_dir / "skills_en.csv"
        occ_file = self.raw_dir / "occupations_en.csv"
        rel_file = self.raw_dir / "occupationSkillRelations_en.csv"
        missing = [p.name for p in (skills_file, occ_file, rel_file) if not p.exists()]
        if missing:
            return {"status": "skipped", "missing_files": missing}

        version = "latest"
        self.register_source(repo, version=version)
        skill_map: dict[str, int] = {}
        occ_map: dict[str, int] = {}

        with skills_file.open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                esco_id = row.get("conceptUri") or row.get("conceptURI") or row.get("id")
                if not esco_id:
                    continue
                preferred = row.get("preferredLabel") or row.get("preferredTerm") or esco_id
                alt = row.get("altLabels") or row.get("alternativeLabel") or ""
                aliases = [a.strip() for a in alt.split("\n") if a.strip()]
                skill = repo.upsert_skill(
                    preferred_name=preferred,
                    slug=slugify(f"esco-{esco_id.split('/')[-1]}"),
                    source="ESCO",
                    source_id=esco_id,
                    aliases=aliases,
                    category=row.get("skillType"),
                    version=version,
                )
                skill_map[esco_id] = skill.id

        with occ_file.open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                esco_id = row.get("conceptUri") or row.get("conceptURI") or row.get("id")
                if not esco_id:
                    continue
                title = row.get("preferredLabel") or row.get("preferredTerm") or esco_id
                occ = repo.upsert_occupation(
                    canonical_title=title,
                    slug=slugify(f"esco-occ-{esco_id.split('/')[-1]}"),
                    description=row.get("description"),
                    category=row.get("iscoGroup"),
                    source_status="esco",
                )
                occ_map[esco_id] = occ.id
                repo.map_occupation_source(
                    occupation_id=occ.id,
                    source="ESCO",
                    source_id=esco_id,
                    source_version=version,
                )

        rel_count = 0
        if rel_file.exists():
            with rel_file.open(encoding="utf-8") as f:
                for row in csv.DictReader(f):
                    occ_id = row.get("occupationUri") or row.get("occupationConceptUri")
                    skill_id = row.get("skillUri") or row.get("skillConceptUri")
                    if occ_id not in occ_map or skill_id not in skill_map:
                        continue
                    rel_type = (row.get("relationType") or "related").lower()
                    if rel_type not in {"required", "optional", "related"}:
                        rel_type = "related"
                    importance_raw = row.get("importance") or row.get("weight")
                    importance = float(importance_raw) if importance_raw not in (None, "") else None
                    repo.link_occupation_skill(
                        occupation_id=occ_map[occ_id],
                        skill_id=skill_map[skill_id],
                        relationship_type=rel_type,
                        source="ESCO",
                        importance=importance,
                        source_id=f"{occ_id}|{skill_id}",
                        version=version,
                    )
                    rel_count += 1

        return {
            "skills": len(skill_map),
            "occupations": len(occ_map),
            "occupation_skill_relationships": rel_count,
        }
