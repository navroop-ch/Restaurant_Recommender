# Phase 2: User Preference and Filtering Service

This folder implements Phase 2 from `docs/phase-wise-architecture.md`.

## What This Phase Covers

- Input validation layer via Pydantic request schema
- Preference normalization utilities
- Deterministic candidate filtering and shortlist scoring
- API endpoint that returns top `N` candidates for Phase 3 (LLM stage)

## Folder Structure

- `src/phase2_filtering_service/schemas.py` - API payload and response models
- `src/phase2_filtering_service/normalization.py` - request normalization logic
- `src/phase2_filtering_service/filtering.py` - filter/scoring engine
- `src/phase2_filtering_service/app.py` - FastAPI app (`/health`, `/shortlist`)
- `tests/test_filtering.py` - deterministic shortlist and rating filter tests
- `requirements.txt` - dependencies

## Data Dependency

By default, the service reads:

`phase1_data_pipeline/data/processed/zomato_processed_latest.parquet`

Override with:

`PHASE2_DATA_PATH=/absolute/path/to/parquet`

## Quick Start

```bash
cd "phase2_filtering_service"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export PYTHONPATH=src
uvicorn phase2_filtering_service.app:app --reload
```

## Sample Request

```json
{
  "location": "Bangalore",
  "budget": "medium",
  "cuisines": ["Italian", "Chinese"],
  "minimum_rating": 4.0,
  "additional_preferences": ["quick service"],
  "top_n": 10
}
```

## Phase 2 Exit Criteria Mapping

- **Working preference API endpoint** -> `POST /shortlist`
- **Deterministic shortlist output** -> stable score + deterministic sort
- **Unit tests for filter logic** -> `tests/test_filtering.py`
