"""Pre-load validation for imported datasets."""
from __future__ import annotations

from collections import defaultdict
from typing import Any

from sqlalchemy import select

from data_layer.db import get_session, init_db
from data_layer.models import (
    LegacySkillMapping,
    OccupationSkill,
    Skill,
    SkillRelation,
)
from data_layer.repositories.data_repository import DataRepository


def validate_dataset() -> dict[str, Any]:
    init_db()
    report: dict[str, Any] = {"issues": [], "summary": {}}

    with get_session() as session:
        repo = DataRepository(session)
        report["summary"] = repo.counts()

        skills = session.scalars(select(Skill)).all()
        slugs = [s.slug for s in skills]
        dup_slugs = {s for s in slugs if slugs.count(s) > 1}
        if dup_slugs:
            report["issues"].append({"type": "duplicate_slugs", "count": len(dup_slugs)})

        for skill in skills:
            if not skill.preferred_name.strip():
                report["issues"].append({"type": "missing_skill_name", "id": skill.id})
            if not skill.source_id:
                report["issues"].append({"type": "missing_source_id", "skill_id": skill.id})

        # Orphan occupation-skill links
        bad_links = session.scalars(
            select(OccupationSkill).where(
                OccupationSkill.skill_id.not_in(select(Skill.id))
            )
        ).all()
        if bad_links:
            report["issues"].append({"type": "broken_occ_skill_links", "count": len(bad_links)})

        # Circular prerequisites (simple 2-cycle detection)
        edges = session.scalars(select(SkillRelation).where(SkillRelation.relation_type == "prerequisite")).all()
        graph: dict[int, set[int]] = defaultdict(set)
        for e in edges:
            graph[e.skill_id].add(e.related_skill_id)
        cycles = 0
        for a, targets in graph.items():
            for b in targets:
                if a in graph.get(b, set()):
                    cycles += 1
        if cycles:
            report["issues"].append({"type": "prerequisite_cycles", "count": cycles})

        unmapped = session.scalars(
            select(LegacySkillMapping).where(LegacySkillMapping.skill_id.is_(None))
        ).all()
        report["summary"]["unmapped_legacy_skills"] = len(unmapped)
        low_conf = session.scalars(
            select(LegacySkillMapping).where(LegacySkillMapping.mapping_confidence < 0.86)
        ).all()
        report["summary"]["low_confidence_mappings"] = len(low_conf)

    report["valid"] = len(report["issues"]) == 0
    return report
