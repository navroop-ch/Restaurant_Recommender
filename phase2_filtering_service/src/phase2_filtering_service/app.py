from __future__ import annotations

import os
import requests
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


def download_data_file() -> None:
    """Download data file if it doesn't exist."""
    data_url = os.getenv("DATA_DOWNLOAD_URL")
    if not data_url:
        return
    
    if DATA_PATH.exists():
        return
    
    # Create directory if it doesn't exist
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    try:
        print(f"Downloading data file from {data_url}")
        response = requests.get(data_url, timeout=30)
        response.raise_for_status()
        
        with open(DATA_PATH, "wb") as f:
            f.write(response.content)
        
        print(f"Data file downloaded successfully to {DATA_PATH}")
    except Exception as e:
        print(f"Failed to download data file: {e}")


app = FastAPI(title="Phase 2 Filtering Service", version="1.0.0")


@app.on_event("startup")
def startup_event():
    """Download data file on startup if needed."""
    download_data_file()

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

