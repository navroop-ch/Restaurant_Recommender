from __future__ import annotations

from .llm_client import LLMClientAdapter
from .parser import parse_recommendations
from .prompt_builder import PROMPT_VERSION, build_prompt
from .schemas import RankedRecommendation, RecommendationRequest, RecommendationResponse


def _fallback_recommendations(request: RecommendationRequest) -> list[RankedRecommendation]:
    ranked = sorted(
        request.candidates,
        key=lambda c: (c.shortlist_score, c.rating or 0.0),
        reverse=True,
    )
    top = ranked[: request.top_n]
    recommendations: list[RankedRecommendation] = []
    for idx, candidate in enumerate(top, start=1):
        rating_text = "unknown rating" if candidate.rating is None else f"rating {candidate.rating:.1f}"
        recommendations.append(
            RankedRecommendation(
                restaurant_name=candidate.restaurant_name,
                rank=idx,
                explanation=(
                    "Fallback ranking used shortlist signals: "
                    f"shortlist score {candidate.shortlist_score:.3f}, {rating_text}, "
                    f"cuisine {candidate.cuisine or 'not specified'}."
                ),
                confidence=max(0.4, min(0.85, candidate.shortlist_score)),
            )
        )
    return recommendations


def generate_recommendations(
    request: RecommendationRequest,
    client: LLMClientAdapter | None = None,
) -> RecommendationResponse:
    llm_client = client or LLMClientAdapter()
    prompt = build_prompt(request, version=PROMPT_VERSION)
    valid_names = [candidate.restaurant_name for candidate in request.candidates]

    try:
        raw = llm_client.complete(prompt=prompt)
        recommendations = parse_recommendations(raw.text, valid_names=valid_names, top_n=request.top_n)
        strategy = f"llm:{raw.model}"
        notes: list[str] = []
    except Exception as exc:  # noqa: BLE001
        recommendations = _fallback_recommendations(request)
        strategy = "fallback:deterministic"
        notes = [f"LLM path failed, fallback used: {type(exc).__name__}"]

    return RecommendationResponse(
        prompt_version=PROMPT_VERSION,
        strategy=strategy,
        recommendations=recommendations,
        notes=notes,
    )

