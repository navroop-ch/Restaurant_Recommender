from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, Field, field_validator


class UserPreferences(BaseModel):
    location: str = Field(..., min_length=1)
    budget: str = Field(..., min_length=1)
    cuisines: List[str] = Field(default_factory=list)
    minimum_rating: float = Field(0.0, ge=0.0, le=5.0)
    additional_preferences: List[str] = Field(default_factory=list)

    @field_validator("location", "budget")
    @classmethod
    def _strip_required_fields(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("field must not be empty")
        return cleaned


class ShortlistCandidate(BaseModel):
    restaurant_name: str
    location: Optional[str] = None
    cuisine: Optional[str] = None
    estimated_cost: Optional[float] = None
    rating: Optional[float] = Field(default=None, ge=0.0, le=5.0)
    shortlist_score: float = Field(ge=0.0)
    score_breakdown: dict = Field(default_factory=dict)


class RecommendationRequest(BaseModel):
    user_preferences: UserPreferences
    candidates: List[ShortlistCandidate] = Field(..., min_length=1)
    top_n: int = Field(5, ge=1, le=20)


class RankedRecommendation(BaseModel):
    restaurant_name: str
    rank: int = Field(ge=1)
    explanation: str = Field(..., min_length=10)
    confidence: float = Field(..., ge=0.0, le=1.0)


class RecommendationResponse(BaseModel):
    prompt_version: str
    strategy: str
    recommendations: List[RankedRecommendation]
    notes: List[str] = Field(default_factory=list)

