# Phase 1: Foundation and Dataset Pipeline

This folder implements Phase 1 from `docs/phase-wise-architecture.md`:

- Load raw Zomato dataset from Hugging Face
- Clean and normalize key fields
- Produce versioned processed outputs
- Generate a data dictionary and run metrics

## Folder Structure

- `src/ingest_zomato.py`: Main ingestion and preprocessing pipeline
- `data/raw/`: Raw dataset snapshots (CSV)
- `data/processed/`: Cleaned dataset snapshots (Parquet) + metrics JSON
- `data/dictionary/`: Data dictionary markdown
- `requirements.txt`: Python dependencies

## Quick Start

1. Create and activate a virtual environment (recommended).
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run pipeline:

   ```bash
   python src/ingest_zomato.py
   ```

## Outputs

Each run creates both `latest` and versioned artifacts:

- `data/raw/zomato_raw_latest.csv`
- `data/processed/zomato_processed_latest.parquet`
- `data/processed/run_metrics_latest.json`
- `data/dictionary/data_dictionary.md`
- plus timestamped copies for reproducibility

## Supported Normalization (Phase 1 Scope)

- Column alias resolution to canonical fields:
  - `restaurant_name`, `location`, `cuisine`, `estimated_cost`, `rating`
- Location normalization for common city aliases
- Cuisine string cleanup (separator normalization)
- Numeric extraction for cost/rating formats (e.g., `4.2/5`, `500 for two`, `300-600`)
- Duplicate reduction on key business attributes

## Exit Criteria Mapping

Phase 1 architecture exit criteria supported by this implementation:

- **Pipeline runs end-to-end without manual edits** -> `python src/ingest_zomato.py`
- **Mandatory fields mostly complete** -> validated + recorded in `run_metrics_latest.json`
