"""SQLAlchemy models for the unified data layer."""
from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlalchemy import (
    JSON,
    DateTime,
    Float,
    ForeignKey,
    Index,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from data_layer.models.base import Base


class DataSource(Base):
    __tablename__ = "data_sources"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    url: Mapped[Optional[str]] = mapped_column(String(512))
    description: Mapped[Optional[str]] = mapped_column(Text)
    license: Mapped[Optional[str]] = mapped_column(String(256))
    version: Mapped[Optional[str]] = mapped_column(String(64))
    retrieved_at: Mapped[Optional[datetime]] = mapped_column(DateTime)


class Skill(Base):
    __tablename__ = "skills"
    __table_args__ = (
        UniqueConstraint("source", "source_id", name="uq_skill_source"),
        Index("ix_skills_slug", "slug"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    preferred_name: Mapped[str] = mapped_column(String(256), nullable=False)
    slug: Mapped[str] = mapped_column(String(256), unique=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    aliases: Mapped[list] = mapped_column(JSON, default=list)
    category: Mapped[Optional[str]] = mapped_column(String(128))
    source: Mapped[str] = mapped_column(String(64), nullable=False)
    source_id: Mapped[str] = mapped_column(String(128), nullable=False)
    version: Mapped[Optional[str]] = mapped_column(String(64))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    legacy_mappings: Mapped[list["LegacySkillMapping"]] = relationship(back_populates="skill")
    occupation_links: Mapped[list["OccupationSkill"]] = relationship(back_populates="skill")


class Occupation(Base):
    __tablename__ = "occupations"
    __table_args__ = (Index("ix_occupations_slug", "slug"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    canonical_title: Mapped[str] = mapped_column(String(256), nullable=False)
    slug: Mapped[str] = mapped_column(String(256), unique=True, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    category: Mapped[Optional[str]] = mapped_column(String(128))
    aliases: Mapped[list] = mapped_column(JSON, default=list)
    source_status: Mapped[str] = mapped_column(String(32), default="legacy")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow
    )

    source_mappings: Mapped[list["OccupationSourceMapping"]] = relationship(
        back_populates="occupation"
    )
    legacy_mappings: Mapped[list["LegacyCareerMapping"]] = relationship(
        back_populates="occupation"
    )
    skill_links: Mapped[list["OccupationSkill"]] = relationship(back_populates="occupation")
    labor_snapshots: Mapped[list["LaborMarketSnapshot"]] = relationship(
        back_populates="occupation"
    )


class OccupationSourceMapping(Base):
    """Maps internal occupation to ESCO / O*NET / other source records."""

    __tablename__ = "occupation_source_mappings"
    __table_args__ = (
        UniqueConstraint("source", "source_id", name="uq_occ_source_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    occupation_id: Mapped[int] = mapped_column(ForeignKey("occupations.id"), nullable=False)
    source: Mapped[str] = mapped_column(String(64), nullable=False)
    source_id: Mapped[str] = mapped_column(String(128), nullable=False)
    source_version: Mapped[Optional[str]] = mapped_column(String(64))
    mapping_method: Mapped[str] = mapped_column(String(32), default="import")
    mapping_confidence: Mapped[float] = mapped_column(Float, default=1.0)
    retrieved_at: Mapped[Optional[datetime]] = mapped_column(DateTime)

    occupation: Mapped["Occupation"] = relationship(back_populates="source_mappings")


class OccupationSkill(Base):
    __tablename__ = "occupation_skills"
    __table_args__ = (
        UniqueConstraint("occupation_id", "skill_id", "relationship_type", name="uq_occ_skill_rel"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    occupation_id: Mapped[int] = mapped_column(ForeignKey("occupations.id"), nullable=False)
    skill_id: Mapped[int] = mapped_column(ForeignKey("skills.id"), nullable=False)
    relationship_type: Mapped[str] = mapped_column(String(32), nullable=False)
    importance: Mapped[Optional[float]] = mapped_column(Float)
    source: Mapped[str] = mapped_column(String(64), nullable=False)
    source_id: Mapped[Optional[str]] = mapped_column(String(128))
    version: Mapped[Optional[str]] = mapped_column(String(64))

    occupation: Mapped["Occupation"] = relationship(back_populates="skill_links")
    skill: Mapped["Skill"] = relationship(back_populates="occupation_links")


class SkillRelation(Base):
    __tablename__ = "skill_relations"
    __table_args__ = (
        UniqueConstraint(
            "skill_id", "related_skill_id", "relation_type", "source", name="uq_skill_relation"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    skill_id: Mapped[int] = mapped_column(ForeignKey("skills.id"), nullable=False)
    related_skill_id: Mapped[int] = mapped_column(ForeignKey("skills.id"), nullable=False)
    relation_type: Mapped[str] = mapped_column(String(32), nullable=False)
    weight: Mapped[Optional[float]] = mapped_column(Float)
    source: Mapped[str] = mapped_column(String(64), nullable=False)
    source_version: Mapped[Optional[str]] = mapped_column(String(64))


class LaborMarketSnapshot(Base):
    __tablename__ = "labor_market_snapshots"
    __table_args__ = (
        Index("ix_labor_occ_loc", "occupation_id", "location", "source", "period"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    occupation_id: Mapped[int] = mapped_column(ForeignKey("occupations.id"), nullable=False)
    location: Mapped[str] = mapped_column(String(128), default="US")
    country: Mapped[str] = mapped_column(String(8), default="US")
    source: Mapped[str] = mapped_column(String(64), nullable=False)
    source_id: Mapped[Optional[str]] = mapped_column(String(128))
    period: Mapped[Optional[str]] = mapped_column(String(32))
    employment: Mapped[Optional[int]] = mapped_column()
    projected_employment: Mapped[Optional[int]] = mapped_column()
    growth_rate: Mapped[Optional[float]] = mapped_column(Float)
    annual_openings: Mapped[Optional[int]] = mapped_column()
    median_salary: Mapped[Optional[int]] = mapped_column()
    currency: Mapped[str] = mapped_column(String(8), default="USD")
    education_requirement: Mapped[Optional[str]] = mapped_column(String(256))
    experience_requirement: Mapped[Optional[str]] = mapped_column(String(256))
    retrieved_at: Mapped[Optional[datetime]] = mapped_column(DateTime)
    extra: Mapped[dict] = mapped_column(JSON, default=dict)

    occupation: Mapped["Occupation"] = relationship(back_populates="labor_snapshots")


class LegacyCareerMapping(Base):
    __tablename__ = "legacy_career_mappings"
    __table_args__ = (UniqueConstraint("legacy_name", name="uq_legacy_career"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    legacy_name: Mapped[str] = mapped_column(String(256), nullable=False)
    occupation_id: Mapped[Optional[int]] = mapped_column(ForeignKey("occupations.id"))
    mapping_method: Mapped[str] = mapped_column(String(32), default="exact")
    mapping_confidence: Mapped[float] = mapped_column(Float, default=1.0)
    review_status: Mapped[str] = mapped_column(String(32), default="accepted")

    occupation: Mapped[Optional["Occupation"]] = relationship(back_populates="legacy_mappings")


class LegacySkillMapping(Base):
    __tablename__ = "legacy_skill_mappings"
    __table_args__ = (
        UniqueConstraint("legacy_name", "legacy_namespace", name="uq_legacy_skill_ns"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    legacy_name: Mapped[str] = mapped_column(String(256), nullable=False)
    legacy_namespace: Mapped[str] = mapped_column(String(32), nullable=False)
    skill_id: Mapped[Optional[int]] = mapped_column(ForeignKey("skills.id"))
    mapping_method: Mapped[str] = mapped_column(String(32), default="exact")
    mapping_confidence: Mapped[float] = mapped_column(Float, default=1.0)
    review_status: Mapped[str] = mapped_column(String(32), default="accepted")

    skill: Mapped[Optional["Skill"]] = relationship(back_populates="legacy_mappings")


class LegacyCareerMetadata(Base):
    """CAREERLAB-specific fields not yet source-backed (until labor snapshots exist)."""

    __tablename__ = "legacy_career_metadata"

    id: Mapped[int] = mapped_column(primary_key=True)
    legacy_name: Mapped[str] = mapped_column(String(256), unique=True, nullable=False)
    occupation_id: Mapped[Optional[int]] = mapped_column(ForeignKey("occupations.id"))
    payload: Mapped[dict] = mapped_column(JSON, default=dict)
    classification: Mapped[str] = mapped_column(String(32), default="HEURISTIC")


class AutomationEvidence(Base):
    __tablename__ = "automation_evidence"

    id: Mapped[int] = mapped_column(primary_key=True)
    occupation_id: Mapped[int] = mapped_column(ForeignKey("occupations.id"), nullable=False)
    automation_evidence: Mapped[Optional[str]] = mapped_column(Text)
    automation_source: Mapped[Optional[str]] = mapped_column(String(64))
    automation_period: Mapped[Optional[str]] = mapped_column(String(32))
    automation_confidence: Mapped[Optional[float]] = mapped_column(Float)
