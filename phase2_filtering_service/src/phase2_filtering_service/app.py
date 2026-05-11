from __future__ import annotations

import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .filtering import load_dataset, shortlist
from .schemas import PreferenceRequest, ShortlistResponse


def _default_data_path() -> Path:
    return (
        Path(__file__).resolve().parents[3]
        / "phase1_data_pipeline"
        / "data"
        / "processed"
        / "zomato_processed_latest.parquet"
    )


DATA_PATH = Path(os.getenv("PHASE2_DATA_PATH", str(_default_data_path()))).resolve()

app = FastAPI(title="Phase 2 Filtering Service", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "data_path": str(DATA_PATH)}


@app.post("/shortlist", response_model=ShortlistResponse)
def get_shortlist(request: PreferenceRequest) -> ShortlistResponse:
    try:
        df = load_dataset(DATA_PATH)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    response = shortlist(df, request)
    return response

