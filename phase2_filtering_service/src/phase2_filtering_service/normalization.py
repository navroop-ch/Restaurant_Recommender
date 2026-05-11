from __future__ import annotations

import re
from typing import Iterable, List, Optional, Set

from .schemas import BudgetTier, PreferenceRequest


LOCATION_ALIASES = {
    "bengaluru": "bangalore",
    "new delhi": "delhi",
    "delhi ncr": "delhi",
}


def normalize_text(value: Optional[str]) -> str:
    if not value:
        return ""
    text = value.strip().lower()
    text = re.sub(r"\s+", " ", text)
    return text


def normalize_location(value: Optional[str]) -> str:
    text = normalize_text(value)
    return LOCATION_ALIASES.get(text, text)


def normalize_cuisine_set(values: Iterable[str]) -> Set[str]:
    normalized: Set[str] = set()
    for value in values:
        text = normalize_text(value)
        if text:
            normalized.add(text)
    return normalized


def budget_to_cost_range(budget: BudgetTier) -> tuple[float, float]:
    # These are configurable heuristics for Indian city restaurant pricing.
    if budget == BudgetTier.low:
        return (0.0, 500.0)
    if budget == BudgetTier.medium:
        return (500.0, 1500.0)
    return (1500.0, 100000.0)


def normalize_request(request: PreferenceRequest) -> dict:
    cuisines = normalize_cuisine_set(request.cuisines)
    additional = [normalize_text(p) for p in request.additional_preferences if normalize_text(p)]
    return {
        "location": normalize_location(request.location),
        "budget_range": budget_to_cost_range(request.budget),
        "cuisines": cuisines,
        "minimum_rating": float(request.minimum_rating),
        "additional_preferences": additional,
        "top_n": int(request.top_n),
    }

