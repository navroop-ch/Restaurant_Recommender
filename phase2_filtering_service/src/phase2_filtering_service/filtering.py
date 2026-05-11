from __future__ import annotations

from pathlib import Path
from typing import Dict, Tuple

import pandas as pd

from .normalization import normalize_location, normalize_request, normalize_text
from .schemas import PreferenceRequest, RestaurantMatch, ShortlistResponse


def load_dataset(data_path: Path) -> pd.DataFrame:
    if not data_path.exists():
        raise FileNotFoundError(f"Processed dataset not found: {data_path}")
    return pd.read_parquet(data_path)


def _location_match_score(row_location: str, user_location: str) -> float:
    if not user_location:
        return 0.0
    if row_location == user_location:
        return 1.0
    if user_location in row_location or row_location in user_location:
        return 0.5
    return 0.0


def _cuisine_match_score(row_cuisine: str, preferred_cuisines: set[str]) -> float:
    if not preferred_cuisines:
        return 0.0
    row_tokens = {normalize_text(c) for c in row_cuisine.split(",") if normalize_text(c)}
    if not row_tokens:
        return 0.0
    overlap = row_tokens.intersection(preferred_cuisines)
    return len(overlap) / len(preferred_cuisines)


def _budget_match_score(cost: float | None, low: float, high: float) -> float:
    if cost is None or pd.isna(cost):
        return 0.2
    if low <= float(cost) <= high:
        return 1.0
    # Penalize but don't fully drop if close.
    distance = min(abs(float(cost) - low), abs(float(cost) - high))
    return max(0.0, 1.0 - (distance / 2000.0))


def _rating_score(rating: float | None, min_rating: float) -> float:
    if rating is None or pd.isna(rating):
        return 0.2
    rating = float(rating)
    if rating < min_rating:
        return 0.0
    return min(1.0, rating / 5.0)


def _apply_hard_filters(df: pd.DataFrame, normalized_request: dict) -> pd.DataFrame:
    filtered = df.copy()

    min_rating = normalized_request["minimum_rating"]
    filtered = filtered[(filtered["rating"].isna()) | (filtered["rating"] >= min_rating)]

    low, high = normalized_request["budget_range"]
    filtered = filtered[
        (filtered["estimated_cost"].isna())
        | ((filtered["estimated_cost"] >= low) & (filtered["estimated_cost"] <= high))
    ]

    return filtered


def shortlist(df: pd.DataFrame, request: PreferenceRequest) -> ShortlistResponse:
    norm = normalize_request(request)
    scoped = _apply_hard_filters(df, norm)

    user_location = norm["location"]
    pref_cuisines = norm["cuisines"]
    low, high = norm["budget_range"]
    min_rating = norm["minimum_rating"]

    working = scoped.copy()
    working["normalized_location"] = working["location"].fillna("").map(normalize_location)
    working["normalized_cuisine"] = working["cuisine"].fillna("").map(normalize_text)

    working["location_component"] = working["normalized_location"].map(
        lambda loc: _location_match_score(loc, user_location)
    )
    working["cuisine_component"] = working["normalized_cuisine"].map(
        lambda c: _cuisine_match_score(c, pref_cuisines)
    )
    working["budget_component"] = working["estimated_cost"].map(
        lambda cost: _budget_match_score(cost, low, high)
    )
    working["rating_component"] = working["rating"].map(lambda r: _rating_score(r, min_rating))

    # Weighted deterministic shortlist score.
    working["shortlist_score"] = (
        (working["location_component"] * 0.35)
        + (working["cuisine_component"] * 0.30)
        + (working["budget_component"] * 0.20)
        + (working["rating_component"] * 0.15)
    ).round(6)

    # Deterministic sorting: score desc, rating desc, cost asc, name asc.
    working = working.sort_values(
        by=["shortlist_score", "rating", "estimated_cost", "restaurant_name"],
        ascending=[False, False, True, True],
        na_position="last",
        kind="mergesort",
    )

    top = working.head(norm["top_n"]).copy()
    results = []
    for _, row in top.iterrows():
        breakdown = {
            "location_component": float(row["location_component"]),
            "cuisine_component": float(row["cuisine_component"]),
            "budget_component": float(row["budget_component"]),
            "rating_component": float(row["rating_component"]),
        }
        results.append(
            RestaurantMatch(
                restaurant_name=str(row["restaurant_name"]),
                location=None if pd.isna(row["location"]) else str(row["location"]),
                cuisine=None if pd.isna(row["cuisine"]) else str(row["cuisine"]),
                estimated_cost=None if pd.isna(row["estimated_cost"]) else float(row["estimated_cost"]),
                rating=None if pd.isna(row["rating"]) else float(row["rating"]),
                shortlist_score=float(row["shortlist_score"]),
                score_breakdown=breakdown,
            )
        )

    return ShortlistResponse(
        total_candidates=int(len(working)),
        returned_candidates=int(len(results)),
        filters_applied={
            "location": user_location,
            "budget_range": {"min": low, "max": high},
            "minimum_rating": min_rating,
            "cuisines": sorted(list(pref_cuisines)),
            "additional_preferences": norm["additional_preferences"],
        },
        results=results,
    )

