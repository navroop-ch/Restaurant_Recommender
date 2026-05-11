from __future__ import annotations

import json
from typing import Iterable

from .schemas import RankedRecommendation


def _extract_json(text: str) -> dict:
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("No JSON object found in model output")
    payload = text[start : end + 1]
    return json.loads(payload)


def parse_recommendations(
    text: str,
    valid_names: Iterable[str],
    top_n: int,
) -> list[RankedRecommendation]:
    parsed = _extract_json(text)
    recs = parsed.get("recommendations")
    if not isinstance(recs, list):
        raise ValueError("Model output missing recommendations list")

    valid_name_set = {name.strip().lower() for name in valid_names}
    result: list[RankedRecommendation] = []
    seen_names: set[str] = set()
    seen_ranks: set[int] = set()

    for item in recs:
        recommendation = RankedRecommendation(**item)
        normalized_name = recommendation.restaurant_name.strip().lower()
        if normalized_name not in valid_name_set:
            raise ValueError(f"Unknown restaurant in output: {recommendation.restaurant_name}")
        if normalized_name in seen_names:
            raise ValueError("Duplicate restaurant in output")
        if recommendation.rank in seen_ranks:
            raise ValueError("Duplicate rank in output")
        seen_names.add(normalized_name)
        seen_ranks.add(recommendation.rank)
        result.append(recommendation)

    result = sorted(result, key=lambda rec: rec.rank)
    return result[:top_n]

