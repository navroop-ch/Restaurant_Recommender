from __future__ import annotations

from fastapi import FastAPI

from .schemas import RecommendationRequest, RecommendationResponse
from .service import generate_recommendations

app = FastAPI(title="Phase 3 LLM Orchestration Service", version="1.0.0")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/recommend", response_model=RecommendationResponse)
def recommend(request: RecommendationRequest) -> RecommendationResponse:
    return generate_recommendations(request)

