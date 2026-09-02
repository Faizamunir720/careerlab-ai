"""Skill / occupation matching without embeddings."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Optional

from data_layer.normalization.text import alias_variants, atomize, normalize_label, slugify


@dataclass
class MatchResult:
    key: str
    method: str
    confidence: float


def exact_match(needle: str, candidates: dict[str, str]) -> Optional[MatchResult]:
    """candidates: lookup_key -> canonical_key"""
    variants = alias_variants(needle)
    for v in variants:
        if v in candidates:
            return MatchResult(candidates[v], "exact", 1.0)
    return None


def fuzzy_match(needle: str, candidates: dict[str, str], threshold: float = 0.86) -> Optional[MatchResult]:
    from difflib import SequenceMatcher

    best_key = None
    best_score = 0.0
    needle_norm = normalize_label(needle).lower()
    for key in candidates:
        score = SequenceMatcher(None, needle_norm, key.lower()).ratio()
        if score > best_score:
            best_score = score
            best_key = key
    if best_key and best_score >= threshold:
        return MatchResult(candidates[best_key], "fuzzy", round(best_score, 3))
    return None


def build_skill_lookup(skills: Iterable[tuple[str, str]]) -> dict[str, str]:
    """Build alias index: alias -> slug."""
    lookup: dict[str, str] = {}
    for preferred_name, slug in skills:
        for alias in alias_variants(preferred_name):
            lookup[alias] = slug
            lookup[alias.lower()] = slug
            lookup[slug] = slug
            lookup[atomize(preferred_name)] = slug
    return lookup


def resolve_skill_name(name: str, lookup: dict[str, str]) -> MatchResult:
    hit = exact_match(name, lookup)
    if hit:
        return hit
    hit = fuzzy_match(name, lookup)
    if hit:
        return hit
    return MatchResult(slugify(name), "unmapped", 0.0)
