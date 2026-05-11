from __future__ import annotations

import json
from pathlib import Path

from .schemas import RecommendationRequest

PROMPT_VERSION = "v1"


def _prompt_template_path(version: str = PROMPT_VERSION) -> Path:
    return Path(__file__).resolve().parent / "prompts" / f"{version}.md"


def build_prompt(request: RecommendationRequest, version: str = PROMPT_VERSION) -> str:
    template_path = _prompt_template_path(version)
    template = template_path.read_text(encoding="utf-8")

    candidate_payload = [
        {
            "restaurant_name": candidate.restaurant_name,
            "location": candidate.location,
            "cuisine": candidate.cuisine,
            "estimated_cost": candidate.estimated_cost,
            "rating": candidate.rating,
            "shortlist_score": candidate.shortlist_score,
            "score_breakdown": candidate.score_breakdown,
        }
        for candidate in request.candidates
    ]

    preferences_payload = {
        "location": request.user_preferences.location,
        "budget": request.user_preferences.budget,
        "cuisines": request.user_preferences.cuisines,
        "minimum_rating": request.user_preferences.minimum_rating,
        "additional_preferences": request.user_preferences.additional_preferences,
    }

    context_block = json.dumps(
        {
            "user_preferences": preferences_payload,
            "candidates": candidate_payload,
        },
        ensure_ascii=True,
        indent=2,
    )

    instruction_block = template.replace("{top_n}", str(request.top_n))
    return f"{instruction_block}\n\nInput context:\n{context_block}\n"

