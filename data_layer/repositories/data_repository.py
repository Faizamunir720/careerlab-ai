"""Single data-access layer for engines and scripts."""
from __future__ import annotations

from datetime import datetime
from typing import Any, Optional

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload

from data_layer.models import (
    DataSource,
    LaborMarketSnapshot,
    LegacyCareerMapping,
    LegacySkillMapping,
    Occupation,
    OccupationSkill,
    OccupationSourceMapping,
    Skill,
    SkillRelation,
)


class DataRepository:
    def get_occupation_by_source(self, source: str, source_id: str) -> Optional[Occupation]:
        mapping = self.session.scalar(
            select(OccupationSourceMapping).where(
                OccupationSourceMapping.source == source,
                OccupationSourceMapping.source_id == source_id,
            )
        )
        if not mapping:
            return None
        return self.session.get(Occupation, mapping.occupation_id)

    @property
    def session(self) -> Session:
        return self._session

    def __init__(self, session: Session):
        self._session = session

    # --- Skills ---
    def upsert_skill(
        self,
        *,
        preferred_name: str,
        slug: str,
        source: str,
        source_id: str,
        description: str | None = None,
        aliases: list[str] | None = None,
        category: str | None = None,
        version: str | None = None,
    ) -> Skill:
        row = self.session.scalar(
            select(Skill).where(Skill.source == source, Skill.source_id == source_id)
        )
        alias_list = sorted(set(aliases or []))
        if row:
            row.preferred_name = preferred_name
            row.slug = slug
            row.description = description
            row.aliases = alias_list
            row.category = category
            row.version = version
            row.updated_at = datetime.utcnow()
            return row
        row = Skill(
            preferred_name=preferred_name,
            slug=slug,
            description=description,
            aliases=alias_list,
            category=category,
            source=source,
            source_id=source_id,
            version=version,
        )
        self.session.add(row)
        self.session.flush()
        return row

    def get_skill(self, skill_id: int) -> Optional[Skill]:
        return self.session.get(Skill, skill_id)

    def get_skill_by_slug(self, slug: str) -> Optional[Skill]:
        return self.session.scalar(select(Skill).where(Skill.slug == slug))

    def search_skills(self, query: str, limit: int = 50) -> list[Skill]:
        q = f"%{query.lower()}%"
        return list(
            self.session.scalars(
                select(Skill)
                .where(
                    func.lower(Skill.preferred_name).like(q)
                    | func.lower(Skill.slug).like(q)
                )
                .limit(limit)
            )
        )

    # --- Occupations ---
    def upsert_occupation(
        self,
        *,
        canonical_title: str,
        slug: str,
        description: str | None = None,
        category: str | None = None,
        aliases: list[str] | None = None,
        source_status: str = "imported",
    ) -> Occupation:
        row = self.session.scalar(select(Occupation).where(Occupation.slug == slug))
        alias_list = sorted(set(aliases or []))
        if row:
            row.canonical_title = canonical_title
            row.description = description
            row.category = category
            row.aliases = alias_list
            row.source_status = source_status
            row.updated_at = datetime.utcnow()
            return row
        row = Occupation(
            canonical_title=canonical_title,
            slug=slug,
            description=description,
            category=category,
            aliases=alias_list,
            source_status=source_status,
        )
        self.session.add(row)
        self.session.flush()
        return row

    def get_occupation(self, occupation_id: int) -> Optional[Occupation]:
        return self.session.get(Occupation, occupation_id)

    def get_occupation_by_slug(self, slug: str) -> Optional[Occupation]:
        return self.session.scalar(select(Occupation).where(Occupation.slug == slug))

    def search_occupations(self, query: str, limit: int = 50) -> list[Occupation]:
        q = f"%{query.lower()}%"
        return list(
            self.session.scalars(
                select(Occupation)
                .where(
                    func.lower(Occupation.canonical_title).like(q)
                    | func.lower(Occupation.slug).like(q)
                )
                .limit(limit)
            )
        )

    def map_occupation_source(
        self,
        occupation_id: int,
        source: str,
        source_id: str,
        source_version: str | None = None,
        mapping_method: str = "import",
        confidence: float = 1.0,
    ) -> OccupationSourceMapping:
        row = self.session.scalar(
            select(OccupationSourceMapping).where(
                OccupationSourceMapping.source == source,
                OccupationSourceMapping.source_id == source_id,
            )
        )
        if row:
            row.occupation_id = occupation_id
            row.source_version = source_version
            row.mapping_method = mapping_method
            row.mapping_confidence = confidence
            row.retrieved_at = datetime.utcnow()
            return row
        row = OccupationSourceMapping(
            occupation_id=occupation_id,
            source=source,
            source_id=source_id,
            source_version=source_version,
            mapping_method=mapping_method,
            mapping_confidence=confidence,
            retrieved_at=datetime.utcnow(),
        )
        self.session.add(row)
        self.session.flush()
        return row

    def link_occupation_skill(
        self,
        occupation_id: int,
        skill_id: int,
        relationship_type: str,
        source: str,
        importance: float | None = None,
        source_id: str | None = None,
        version: str | None = None,
    ) -> OccupationSkill:
        row = self.session.scalar(
            select(OccupationSkill).where(
                OccupationSkill.occupation_id == occupation_id,
                OccupationSkill.skill_id == skill_id,
                OccupationSkill.relationship_type == relationship_type,
            )
        )
        if row:
            row.importance = importance
            row.source = source
            row.source_id = source_id
            row.version = version
            return row
        row = OccupationSkill(
            occupation_id=occupation_id,
            skill_id=skill_id,
            relationship_type=relationship_type,
            importance=importance,
            source=source,
            source_id=source_id,
            version=version,
        )
        self.session.add(row)
        self.session.flush()
        return row

    def get_occupation_skills(self, occupation_id: int) -> list[OccupationSkill]:
        return list(
            self.session.scalars(
                select(OccupationSkill)
                .options(joinedload(OccupationSkill.skill))
                .where(OccupationSkill.occupation_id == occupation_id)
            )
        )

    def add_skill_relation(
        self,
        skill_id: int,
        related_skill_id: int,
        relation_type: str,
        source: str,
        weight: float | None = None,
        source_version: str | None = None,
    ) -> SkillRelation:
        row = self.session.scalar(
            select(SkillRelation).where(
                SkillRelation.skill_id == skill_id,
                SkillRelation.related_skill_id == related_skill_id,
                SkillRelation.relation_type == relation_type,
                SkillRelation.source == source,
            )
        )
        if row:
            row.weight = weight
            row.source_version = source_version
            return row
        row = SkillRelation(
            skill_id=skill_id,
            related_skill_id=related_skill_id,
            relation_type=relation_type,
            weight=weight,
            source=source,
            source_version=source_version,
        )
        self.session.add(row)
        self.session.flush()
        return row

    def get_related_skills(self, skill_id: int) -> list[SkillRelation]:
        return list(
            self.session.scalars(select(SkillRelation).where(SkillRelation.skill_id == skill_id))
        )

    def add_labor_snapshot(self, **kwargs: Any) -> LaborMarketSnapshot:
        row = LaborMarketSnapshot(**kwargs)
        self.session.add(row)
        self.session.flush()
        return row

    def get_labor_market(
        self, occupation_id: int, location: str = "US", source: str | None = None
    ) -> list[LaborMarketSnapshot]:
        stmt = select(LaborMarketSnapshot).where(
            LaborMarketSnapshot.occupation_id == occupation_id,
            LaborMarketSnapshot.location == location,
        )
        if source:
            stmt = stmt.where(LaborMarketSnapshot.source == source)
        return list(self.session.scalars(stmt.order_by(LaborMarketSnapshot.retrieved_at.desc())))

    def upsert_data_source(self, **kwargs: Any) -> DataSource:
        name = kwargs["name"]
        row = self.session.scalar(select(DataSource).where(DataSource.name == name))
        if row:
            for k, v in kwargs.items():
                setattr(row, k, v)
            return row
        row = DataSource(**kwargs)
        self.session.add(row)
        self.session.flush()
        return row

    def counts(self) -> dict[str, int]:
        return {
            "skills": self.session.scalar(select(func.count()).select_from(Skill)) or 0,
            "occupations": self.session.scalar(select(func.count()).select_from(Occupation)) or 0,
            "occupation_skills": self.session.scalar(select(func.count()).select_from(OccupationSkill))
            or 0,
            "skill_relations": self.session.scalar(select(func.count()).select_from(SkillRelation)) or 0,
            "labor_snapshots": self.session.scalar(select(func.count()).select_from(LaborMarketSnapshot))
            or 0,
            "legacy_career_mappings": self.session.scalar(
                select(func.count()).select_from(LegacyCareerMapping)
            )
            or 0,
            "legacy_skill_mappings": self.session.scalar(
                select(func.count()).select_from(LegacySkillMapping)
            )
            or 0,
        }
