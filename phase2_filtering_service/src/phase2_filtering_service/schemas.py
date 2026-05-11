from __future__ import annotations

from enum import Enum
from typing import List, Optional

from pydantic import BaseModel, Field, field_validator


class BudgetTier(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class PreferenceRequest(BaseModel):
    location: str = Field(..., min_length=1, description="City or locality name")
    budget: BudgetTier
    cuisines: List[str] = Field(default_factory=list, description="Preferred cuisine list")
    minimum_rating: float = Field(0.0, ge=0.0, le=5.0)
    additional_preferences: List[str] = Field(
        default_factory=list,
        description="Optional constraints if available in source data",
    )
    top_n: int = Field(10, ge=1, le=50)

    @field_validator("location")
    @classmethod
    def validate_location(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("location must not be empty")
        return cleaned

    @field_validator("cuisines", mode="before")
    @classmethod
    def normalize_cuisines_input(cls, value: object) -> List[str]:
        if value is None:
            return []
        if isinstance(value, str):
            return [value]
        if isinstance(value, list):
            return [str(v) for v in value]
        raise ValueError("cuisines must be a list of strings")


class RestaurantMatch(BaseModel):
    restaurant_name: str
    location: Optional[str]
    cuisine: Optional[str]
    estimated_cost: Optional[float]
    rating: Optional[float]
    shortlist_score: float
    score_breakdown: dict


class ShortlistResponse(BaseModel):
    total_candidates: int
    returned_candidates: int
    filters_applied: dict
    results: List[RestaurantMatch]

