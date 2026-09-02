"""Bridge canonical DB → legacy engine interfaces."""
from __future__ import annotations

from functools import lru_cache
from typing import Any, Dict, List, Optional

from sqlalchemy import select

from data_layer.db import get_session, init_db
from data_layer.models import (
    LegacyCareerMapping,
    LegacyCareerMetadata,
    LegacySkillMapping,
    Occupation,
    OccupationSkill,
    Skill,
)
from data_layer.repositories.data_repository import DataRepository
from logic import data as legacy_data


def database_is_seeded() -> bool:
    try:
        init_db()
        with get_session() as session:
            repo = DataRepository(session)
            counts = repo.counts()
            return counts["skills"] > 0 and counts["occupations"] > 0
    except Exception:
        return False


@lru_cache(maxsize=1)
def _legacy_skill_name_index() -> dict[int, str]:
    with get_session() as session:
        rows = session.scalars(select(LegacySkillMapping)).all()
        skill_ids = {r.skill_id for r in rows if r.skill_id}
        skills = {
            s.id: s.preferred_name
            for s in session.scalars(select(Skill).where(Skill.id.in_(skill_ids))).all()
        }
        return {r.skill_id: skills[r.skill_id] for r in rows if r.skill_id in skills}


def resolve_legacy_skill_name(name: str, namespace: str = "career") -> str:
    if not database_is_seeded():
        return name
    with get_session() as session:
        row = session.scalar(
            select(LegacySkillMapping).where(
                LegacySkillMapping.legacy_name == name,
                LegacySkillMapping.legacy_namespace == namespace,
            )
        )
        if row and row.skill_id:
            skill = session.get(Skill, row.skill_id)
            if skill:
                return skill.preferred_name
    return name


def get_career_database() -> Dict[str, Any]:
    """Return CAREER_DATABASE-shaped dict; falls back to logic/data.py."""
    if not database_is_seeded():
        return legacy_data.CAREER_DATABASE

    with get_session() as session:
        careers: Dict[str, Any] = {}
        mappings = session.scalars(select(LegacyCareerMapping)).all()
        for mapping in mappings:
            legacy_name = mapping.legacy_name
            meta = session.scalar(
                select(LegacyCareerMetadata).where(LegacyCareerMetadata.legacy_name == legacy_name)
            )
            if not meta or not meta.payload:
                # Preserve original if migration metadata missing
                if legacy_name in legacy_data.CAREER_DATABASE:
                    careers[legacy_name] = legacy_data.CAREER_DATABASE[legacy_name]
                continue

            payload = dict(meta.payload)
            if mapping.occupation_id:
                occ_skills = session.scalars(
                    select(OccupationSkill).where(OccupationSkill.occupation_id == mapping.occupation_id)
                ).all()
                if occ_skills:
                    skills_block: Dict[str, Any] = {}
                    for link in occ_skills:
                        skill = session.get(Skill, link.skill_id)
                        if not skill:
                            continue
                        legacy_skill = session.scalar(
                            select(LegacySkillMapping).where(
                                LegacySkillMapping.skill_id == skill.id,
                                LegacySkillMapping.legacy_namespace == "career",
                            )
                        )
                        display_name = (
                            legacy_skill.legacy_name if legacy_skill else skill.preferred_name
                        )
                        importance = link.importance if link.importance is not None else 0.5
                        skills_block[display_name] = {
                            "required_level": max(1, min(10, int(round(importance * 10)))),
                            "importance": importance,
                            "category": skill.category or "Technical",
                        }
                    if skills_block:
                        payload["skills"] = skills_block

            careers[legacy_name] = payload

        # Ensure all legacy careers present even if mapping incomplete
        for name, data in legacy_data.CAREER_DATABASE.items():
            careers.setdefault(name, data)

        return careers


def get_skill_details() -> Dict[str, Any]:
    if not database_is_seeded():
        return legacy_data.SKILL_DETAILS

    details = dict(legacy_data.SKILL_DETAILS)
    with get_session() as session:
        for skill in session.scalars(select(Skill)).all():
            if skill.preferred_name not in details:
                details[skill.preferred_name] = {
                    "course": "Self-study",
                    "project": "Practise",
                    "difficulty": "Medium",
                    "decay_rate": 0.1,
                }
    return details


def get_skill_detail(skill_name: str) -> Dict[str, Any]:
    canonical = resolve_legacy_skill_name(skill_name, "career")
    details = get_skill_details()
    return details.get(skill_name, details.get(canonical, legacy_data.get_skill_detail(skill_name)))


def get_skill_prerequisites() -> Dict[str, List[str]]:
    return legacy_data.SKILL_PREREQUISITES


def get_all_canonical_skills() -> List[str]:
    if not database_is_seeded():
        skills = set()
        for c in legacy_data.CAREER_DATABASE.values():
            skills.update(c["skills"].keys())
        return sorted(skills)

    with get_session() as session:
        return sorted(s.preferred_name for s in session.scalars(select(Skill)).all())


def get_side_hustle_skill_aliases() -> Dict[str, str]:
    """Map side-hustle legacy atom → canonical preferred_name."""
    if not database_is_seeded():
        return {}
    mapping: Dict[str, str] = {}
    with get_session() as session:
        rows = session.scalars(
            select(LegacySkillMapping).where(LegacySkillMapping.legacy_namespace == "side_hustle")
        ).all()
        for row in rows:
            if row.skill_id:
                skill = session.get(Skill, row.skill_id)
                if skill:
                    mapping[row.legacy_name] = skill.preferred_name
    return mapping
