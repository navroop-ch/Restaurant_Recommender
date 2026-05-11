from __future__ import annotations

import pandas as pd

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from phase2_filtering_service.filtering import shortlist
from phase2_filtering_service.schemas import BudgetTier, PreferenceRequest


def _sample_df() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "restaurant_name": "Alpha Dine",
                "location": "Bangalore",
                "cuisine": "italian, continental",
                "estimated_cost": 700.0,
                "rating": 4.5,
            },
            {
                "restaurant_name": "Budget Bites",
                "location": "Bangalore",
                "cuisine": "south indian, fast food",
                "estimated_cost": 250.0,
                "rating": 4.2,
            },
            {
                "restaurant_name": "City Wok",
                "location": "Delhi",
                "cuisine": "chinese",
                "estimated_cost": 900.0,
                "rating": 4.6,
            },
        ]
    )


def test_shortlist_deterministic_order() -> None:
    df = _sample_df()
    request = PreferenceRequest(
        location="Bengaluru",
        budget=BudgetTier.medium,
        cuisines=["Italian"],
        minimum_rating=4.0,
        top_n=2,
    )

    first = shortlist(df, request)
    second = shortlist(df, request)

    assert [r.restaurant_name for r in first.results] == [r.restaurant_name for r in second.results]
    assert first.returned_candidates == 2


def test_minimum_rating_filter() -> None:
    df = _sample_df()
    request = PreferenceRequest(
        location="Bangalore",
        budget=BudgetTier.medium,
        cuisines=[],
        minimum_rating=4.6,
        top_n=5,
    )
    response = shortlist(df, request)
    assert all((r.rating is None) or (r.rating >= 4.6) for r in response.results)

