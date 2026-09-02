"""Import existing CAREERLAB Python dictionaries into canonical tables."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

from sqlalchemy import select

from data_layer.db import get_session, init_db
from data_layer.models import LegacyCareerMapping, LegacyCareerMetadata, LegacySkillMapping, Skill
from data_layer.normalization.mappings import build_skill_lookup, resolve_skill_name
from data_layer.normalization.text import alias_variants, atomize, slugify
from data_layer.repositories.data_repository import DataRepository
from logic import data as legacy_data
from side_hustle_data import SIDE_HUSTLES, get_all_skills as side_hustle_skill_atoms

REPORT_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"


def _classify_career_field(field: str, value: Any) -> str:
    heuristic_fields = {
        "stress_level",
        "learning_curve",
        "remote_friendliness",
        "automation_risk",
        "job_probability",
        "market_trend",
    }
    demo_fields = {"description"}
    if field in {"base_salary", "salary_range"}:
        return "HEURISTIC"
    if field in heuristic_fields:
        return "HEURISTIC"
    if field in demo_fields:
        return "DEMO-ONLY"
    return "UNKNOWN"


def migrate_legacy() -> dict[str, Any]:
    init_db()
    report: dict[str, Any] = {
        "mapped_skills": [],
        "unmapped_skills": [],
        "duplicate_skills": [],
        "mapped_careers": [],
        "unmapped_careers": [],
        "ambiguous_mappings": [],
    }

    career_skill_names = set()
    for career in legacy_data.CAREER_DATABASE.values():
        career_skill_names.update(career["skills"].keys())

    all_legacy_skill_names = set(legacy_data.SKILL_DETAILS.keys()) | career_skill_names
    side_skills = set(side_hustle_skill_atoms())

    slug_to_skill_id: dict[str, int] = {}

    with get_session() as session:
        repo = DataRepository(session)

        repo.upsert_data_source(
            name="CAREERLAB_LEGACY",
            url="internal://logic/data.py",
            description="Original hardcoded career knowledge base",
            license="project-internal",
            version="1.0.0",
            retrieved_at=datetime.utcnow(),
        )

        # --- Canonical skills from SKILL_DETAILS + career-only names ---
        for skill_name in sorted(all_legacy_skill_names):
            slug = slugify(skill_name)
            detail = legacy_data.SKILL_DETAILS.get(skill_name, {})
            category = detail.get("category", "General")
            skill = repo.upsert_skill(
                preferred_name=skill_name,
                slug=slug,
                source="CAREERLAB_LEGACY",
                source_id=f"legacy_skill_{slug}",
                description=detail.get("description"),
                aliases=sorted(set(alias_variants(skill_name)) - {skill_name}),
                category=category,
                version="1.0.0",
            )
            slug_to_skill_id[slug] = skill.id

            legacy_row = session.scalar(
                select(LegacySkillMapping).where(
                    LegacySkillMapping.legacy_name == skill_name,
                    LegacySkillMapping.legacy_namespace == "career",
                )
            )
            if not legacy_row:
                session.add(
                    LegacySkillMapping(
                        legacy_name=skill_name,
                        legacy_namespace="career",
                        skill_id=skill.id,
                        mapping_method="exact",
                        mapping_confidence=1.0,
                        review_status="accepted",
                    )
                )
            report["mapped_skills"].append(skill_name)

        lookup = build_skill_lookup(
            (s.preferred_name, s.slug) for s in session.scalars(select(Skill)).all()
        )

        # --- Side hustle skills → canonical (merge duplicates) ---
        for atom in sorted(side_skills):
            display = atom.replace("_", " ").title()
            match = resolve_skill_name(atom, lookup)
            if match.confidence >= 0.86:
                skill = repo.get_skill_by_slug(match.key)
                method = match.method
                conf = match.confidence
                if skill:
                    aliases = set(skill.aliases or [])
                    aliases.add(atom)
                    aliases.add(display)
                    skill.aliases = sorted(aliases)
                    report["mapped_skills"].append(atom)
                else:
                    skill = repo.upsert_skill(
                        preferred_name=display,
                        slug=match.key,
                        source="CAREERLAB_LEGACY",
                        source_id=f"side_hustle_{atom}",
                        aliases=sorted(set(alias_variants(atom)) | {atom, display}),
                        category="Side Hustle",
                        version="1.0.0",
                    )
                    report["unmapped_skills"].append(atom)
                    method = "created"
                    conf = 0.5
            else:
                skill = repo.upsert_skill(
                    preferred_name=display,
                    slug=slugify(atom),
                    source="CAREERLAB_LEGACY",
                    source_id=f"side_hustle_{atom}",
                    aliases=sorted(set(alias_variants(atom)) | {atom}),
                    category="Side Hustle",
                    version="1.0.0",
                )
                method = "side_hustle_atom"
                conf = 0.7
                report["ambiguous_mappings"].append({"skill": atom, "method": method, "confidence": conf})

            existing = session.scalar(
                select(LegacySkillMapping).where(
                    LegacySkillMapping.legacy_name == atom,
                    LegacySkillMapping.legacy_namespace == "side_hustle",
                )
            )
            if not existing:
                session.add(
                    LegacySkillMapping(
                        legacy_name=atom,
                        legacy_namespace="side_hustle",
                        skill_id=skill.id,
                        mapping_method=method,
                        mapping_confidence=conf,
                        review_status="accepted" if conf >= 0.86 else "review",
                    )
                )

        # --- Occupations from 25 careers ---
        for legacy_name, career_data in legacy_data.CAREER_DATABASE.items():
            occ = repo.upsert_occupation(
                canonical_title=legacy_name,
                slug=slugify(legacy_name),
                description=career_data.get("description"),
                category=career_data.get("category"),
                aliases=[legacy_name],
                source_status="legacy_mapped",
            )

            for skill_name, skill_meta in career_data["skills"].items():
                skill_slug = slugify(skill_name)
                skill_id = slug_to_skill_id.get(skill_slug)
                if not skill_id:
                    sk = repo.get_skill_by_slug(skill_slug)
                    skill_id = sk.id if sk else None
                if skill_id:
                    importance = float(skill_meta.get("importance", 0.5))
                    rel = "required" if importance >= 0.7 else "optional"
                    repo.link_occupation_skill(
                        occupation_id=occ.id,
                        skill_id=skill_id,
                        relationship_type=rel,
                        source="CAREERLAB_LEGACY",
                        importance=importance,
                        source_id=f"{slugify(legacy_name)}:{skill_slug}",
                        version="1.0.0",
                    )

            payload = dict(career_data)
            existing_meta = session.scalar(
                select(LegacyCareerMetadata).where(
                    LegacyCareerMetadata.legacy_name == legacy_name
                )
            )
            if existing_meta:
                existing_meta.occupation_id = occ.id
                existing_meta.payload = payload
                existing_meta.classification = "HEURISTIC"
            else:
                session.add(
                    LegacyCareerMetadata(
                        legacy_name=legacy_name,
                        occupation_id=occ.id,
                        payload=payload,
                        classification="HEURISTIC",
                    )
                )

            lm = session.scalar(
                select(LegacyCareerMapping).where(LegacyCareerMapping.legacy_name == legacy_name)
            )
            if not lm:
                session.add(
                    LegacyCareerMapping(
                        legacy_name=legacy_name,
                        occupation_id=occ.id,
                        mapping_method="exact",
                        mapping_confidence=1.0,
                        review_status="accepted",
                    )
                )
            report["mapped_careers"].append(legacy_name)

        # Skill prerequisites → relation rows (evidence: legacy DAG only)
        for skill_name, prereqs in legacy_data.SKILL_PREREQUISITES.items():
            parent_slug = slugify(skill_name)
            parent = repo.get_skill_by_slug(parent_slug)
            if not parent:
                continue
            for pre in prereqs:
                child = repo.get_skill_by_slug(slugify(pre))
                if not child or child.id == parent.id:
                    continue
                repo.add_skill_relation(
                    skill_id=child.id,
                    related_skill_id=parent.id,
                    relation_type="prerequisite",
                    source="CAREERLAB_LEGACY",
                    weight=1.0,
                    source_version="1.0.0",
                )

        counts = repo.counts()
        report["counts"] = counts

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    out = REPORT_DIR / "legacy_migration_report.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


def ensure_legacy_migrated() -> dict[str, Any]:
    init_db()
    with get_session() as session:
        repo = DataRepository(session)
        if repo.counts()["skills"] > 0:
            return {"status": "already_migrated", "counts": repo.counts()}
    return {"status": "migrated", **migrate_legacy()}
