"""Shared importer utilities."""
from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path
from typing import Any

from data_layer.db import get_session, init_db
from data_layer.repositories.data_repository import DataRepository

RAW_ROOT = Path(__file__).resolve().parents[2] / "data" / "raw"


class BaseImporter(ABC):
    source_name: str
    license_note: str
    default_url: str
    raw_subdir: str | None = None

    def __init__(self):
        folder = self.raw_subdir or self.source_name.lower().replace("*", "net").replace("&", "")
        self.raw_dir = RAW_ROOT / folder

    @abstractmethod
    def import_data(self, repo: DataRepository) -> dict[str, Any]:
        ...

    def register_source(self, repo: DataRepository, version: str | None = None) -> None:
        repo.upsert_data_source(
            name=self.source_name,
            url=self.default_url,
            description=f"{self.source_name} occupational/skills dataset",
            license=self.license_note,
            version=version,
            retrieved_at=datetime.utcnow(),
        )

    def run(self) -> dict[str, Any]:
        init_db()
        with get_session() as session:
            repo = DataRepository(session)
            if not self.raw_dir.exists():
                return {
                    "source": self.source_name,
                    "status": "skipped",
                    "reason": f"Missing raw directory: {self.raw_dir}",
                    "hint": f"Place source files under {self.raw_dir} and re-run.",
                }
            result = self.import_data(repo)
            result["source"] = self.source_name
            result["status"] = result.get("status", "ok")
            return result
