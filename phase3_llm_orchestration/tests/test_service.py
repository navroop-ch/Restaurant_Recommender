from __future__ import annotations

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.phase3_llm_orchestration.llm_client import LLMResult
from src.phase3_llm_orchestration.schemas import (
    RecommendationRequest,
    ShortlistCandidate,
    UserPreferences,
)
from src.phase3_llm_orchestration.service import generate_recommendations


class StubLLMClient:
    def __init__(self, text: str, model: str = "stub-model", should_raise: bool = False) -> None:
        self.text = text
        self.model = model
        self.should_raise = should_raise

    def complete(self, prompt: str) -> LLMResult:
        if self.should_raise:
            raise TimeoutError("simulated timeout")
        return LLMResult(text=self.text, model=self.model)


def _request_fixture() -> RecommendationRequest:
    return RecommendationRequest(
        user_preferences=UserPreferences(
            location="Bangalore",
            budget="medium",
            cuisines=["Italian", "Chinese"],
            minimum_rating=4.0,
            additional_preferences=["quick service"],
        ),
        top_n=2,
        candidates=[
            ShortlistCandidate(
                restaurant_name="Cafe Roma",
                location="Bangalore",
                cuisine="Italian",
                estimated_cost=900,
                rating=4.3,
                shortlist_score=0.82,
                score_breakdown={},
            ),
            ShortlistCandidate(
                restaurant_name="Wok House",
                location="Bangalore",
                cuisine="Chinese",
                estimated_cost=800,
                rating=4.2,
                shortlist_score=0.80,
                score_breakdown={},
            ),
        ],
    )


def test_llm_recommendations_are_parsed_with_guardrails() -> None:
    req = _request_fixture()
    llm_json = """
    {
      "recommendations": [
        {
          "restaurant_name": "Cafe Roma",
          "rank": 1,
          "explanation": "Strong cuisine fit and good rating for the requested budget.",
          "confidence": 0.91
        },
        {
          "restaurant_name": "Wok House",
          "rank": 2,
          "explanation": "Matches preferred cuisine and stays within cost preference.",
          "confidence": 0.84
        }
      ]
    }
    """
    response = generate_recommendations(req, client=StubLLMClient(text=llm_json))
    assert response.strategy.startswith("llm:")
    assert len(response.recommendations) == 2
    assert response.recommendations[0].restaurant_name == "Cafe Roma"


def test_fallback_triggers_when_llm_call_fails() -> None:
    req = _request_fixture()
    response = generate_recommendations(req, client=StubLLMClient(text="", should_raise=True))
    assert response.strategy == "fallback:deterministic"
    assert len(response.recommendations) == 2
    assert response.notes

