"""Internal data API — engines should use this instead of raw tables."""
from __future__ import annotations

from typing import Any, Optional

from data_layer.db import get_session, init_db
from data_layer.legacy_adapter import (
    database_is_seeded,
    get_all_canonical_skills,
    get_career_database,
    get_skill_detail,
    resolve_legacy_skill_name,
)
from data_layer.repositories.data_repository import DataRepository


def get_occupation(occupation_id: int):
    init_db()
    with get_session() as session:
        return DataRepository(session).get_occupation(occupation_id)


def get_skill(skill_id: int):
    init_db()
    with get_session() as session:
        return DataRepository(session).get_skill(skill_id)


def get_occupation_skills(occupation_id: int):
    init_db()
    with get_session() as session:
        return DataRepository(session).get_occupation_skills(occupation_id)


def get_related_skills(skill_id: int):
    init_db()
    with get_session() as session:
        return DataRepository(session).get_related_skills(skill_id)


def get_labor_market(occupation_id: int, location: str = "US", source: str | None = None):
    init_db()
    with get_session() as session:
        return DataRepository(session).get_labor_market(occupation_id, location, source)


def search_occupations(query: str, limit: int = 50):
    init_db()
    with get_session() as session:
        return DataRepository(session).search_occupations(query, limit)


def search_skills(query: str, limit: int = 50):
    init_db()
    with get_session() as session:
        return DataRepository(session).search_skills(query, limit)


def legacy_career_database() -> dict[str, Any]:
    return get_career_database()


def status() -> dict[str, Any]:
    init_db()
    if not database_is_seeded():
        return {"seeded": False}
    with get_session() as session:
        return {"seeded": True, "counts": DataRepository(session).counts()}
