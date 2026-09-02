#!/usr/bin/env python3
"""Human-readable data layer status report."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from data_layer.db import get_session, init_db
from data_layer.repositories.data_repository import DataRepository
from data_layer.validation import validate_dataset
from sqlalchemy import select
from data_layer.models import DataSource, LegacyCareerMapping, LegacySkillMapping


def main() -> int:
    init_db()
    validation = validate_dataset()

    with get_session() as session:
        repo = DataRepository(session)
        counts = repo.counts()
        sources = [
            {"name": s.name, "version": s.version, "license": s.license}
            for s in session.scalars(select(DataSource)).all()
        ]
        unmapped_careers = len(
            session.scalars(
                select(LegacyCareerMapping).where(LegacyCareerMapping.occupation_id.is_(None))
            ).all()
        )
        ambiguous_skills = len(
            session.scalars(
                select(LegacySkillMapping).where(LegacySkillMapping.mapping_confidence < 0.86)
            ).all()
        )

    lines = [
        "# CAREERLAB Data Layer Report",
        "",
        "## Counts",
        f"- Skills: {counts['skills']}",
        f"- Occupations: {counts['occupations']}",
        f"- Occupation-skill links: {counts['occupation_skills']}",
        f"- Skill relations: {counts['skill_relations']}",
        f"- Labor snapshots: {counts['labor_snapshots']}",
        "",
        "## Sources integrated",
    ]
    if sources:
        for s in sources:
            lines.append(
                f"- {s['name']} v{s['version'] or '?'} ({s['license'] or 'license unknown'})"
            )
    else:
        lines.append("- None registered yet")

    lines.extend(
        [
            "",
            "## Legacy mapping",
            f"- Mapped careers: {counts['legacy_career_mappings']}",
            f"- Mapped skill aliases: {counts['legacy_skill_mappings']}",
            f"- Unmapped careers: {unmapped_careers}",
            f"- Ambiguous/low-confidence skill mappings: {ambiguous_skills}",
            "",
            "## Validation",
            f"- Valid: {validation['valid']}",
            f"- Issues: {len(validation['issues'])}",
            "",
            "## Next step (engines)",
            "Wire recommendation/planner to read occupation-skill + labor snapshots via DataRepository;",
            "replace HEURISTIC salary/job_probability fields with BLS/PBS snapshots where available.",
        ]
    )

    text = "\n".join(lines)
    out = ROOT / "data" / "processed" / "DATA_LAYER_REPORT.md"
    out.write_text(text, encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
