"""String normalization for canonical IDs."""
from __future__ import annotations

import re
import unicodedata


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = text.lower().strip()
    text = re.sub(r"[/\\|]+", "-", text)
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text or "unknown"


def atomize(text: str) -> str:
    """Side-hustle / Prolog style: snake_case."""
    return slugify(text).replace("-", "_")


def normalize_label(text: str) -> str:
    return " ".join(text.strip().split())


def alias_variants(name: str) -> list[str]:
    """Generate comparable alias forms without inventing semantics."""
    base = normalize_label(name)
    variants = {
        base,
        base.lower(),
        slugify(base),
        atomize(base),
        base.replace("/", " "),
        base.replace("-", " "),
    }
    return sorted(v for v in variants if v)
