from __future__ import annotations

import argparse
import hashlib
import json
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

import pandas as pd
from datasets import load_dataset


REQUIRED_CANONICAL_COLUMNS = ["restaurant_name", "location", "cuisine", "estimated_cost", "rating"]
PLACEHOLDER_NAMES = {"n/a", "na", "-", "unknown", "none", ""}
LOCATION_NORMALIZATION = {
    "bengaluru": "bangalore",
    "bangalore ": "bangalore",
    "new delhi": "delhi",
    "delhi ncr": "delhi",
}


@dataclass(frozen=True)
class RunArtifacts:
    raw_csv_path: Path
    processed_parquet_path: Path
    schema_doc_path: Path
    metrics_path: Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Phase 1: Zomato ingestion and preprocessing pipeline.")
    parser.add_argument(
        "--dataset-id",
        default="ManikaSaini/zomato-restaurant-recommendation",
        help="Hugging Face dataset identifier.",
    )
    parser.add_argument(
        "--split",
        default="train",
        help="Dataset split to ingest.",
    )
    parser.add_argument(
        "--output-root",
        default=str(Path(__file__).resolve().parents[1] / "data"),
        help="Output data root containing raw/, processed/, and dictionary/ folders.",
    )
    parser.add_argument(
        "--snapshot-id",
        default=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"),
        help="Version id for this run.",
    )
    return parser.parse_args()


def _normalize_column_name(name: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", name.strip().lower())
    return re.sub(r"_+", "_", cleaned).strip("_")


def _discover_column(df: pd.DataFrame, candidates: Iterable[str]) -> Optional[str]:
    existing = {_normalize_column_name(c): c for c in df.columns}
    for candidate in candidates:
        normalized = _normalize_column_name(candidate)
        if normalized in existing:
            return existing[normalized]
    return None


def _build_column_mapping(df: pd.DataFrame) -> Dict[str, str]:
    # Flexible discovery for common dataset naming variations.
    mapping_candidates = {
        "restaurant_name": ["restaurant_name", "name", "restaurant", "res_name"],
        "location": ["location", "city", "area", "address"],
        "cuisine": ["cuisine", "cuisines", "food_type"],
        "estimated_cost": [
            "estimated_cost",
            "cost",
            "average_cost_for_two",
            "price_for_two",
            "approx_cost_for_two_people",
            "approx_cost_for_two",
        ],
        "rating": ["rating", "aggregate_rating", "user_rating", "ratings", "rate"],
    }

    mapping: Dict[str, str] = {}
    for canonical, candidates in mapping_candidates.items():
        source_col = _discover_column(df, candidates)
        if source_col:
            mapping[canonical] = source_col
    return mapping


def _normalize_location(location: object) -> Optional[str]:
    if pd.isna(location):
        return None
    text = str(location).strip().lower()
    text = re.sub(r"\s+", " ", text)
    return LOCATION_NORMALIZATION.get(text, text)


def _normalize_cuisine(cuisine: object) -> Optional[str]:
    if pd.isna(cuisine):
        return None
    text = str(cuisine).strip().lower()
    text = re.sub(r"\s*[|/]\s*", ", ", text)
    text = re.sub(r"\s*,\s*", ", ", text)
    text = re.sub(r"\s+", " ", text)
    return text or None


def _extract_numeric(value: object) -> Optional[float]:
    if pd.isna(value):
        return None
    text = str(value).strip().lower()
    if text in {"new", "-", "nan", "none", ""}:
        return None
    numbers = re.findall(r"\d+(?:\.\d+)?", text.replace(",", ""))
    if not numbers:
        return None
    # If range appears (300-600), pick mean to keep one normalized value.
    floats = [float(n) for n in numbers]
    return sum(floats) / len(floats)


def _normalize_name(name: object) -> Optional[str]:
    if pd.isna(name):
        return None
    text = str(name).strip()
    normalized = re.sub(r"\s+", " ", text)
    if normalized.lower() in PLACEHOLDER_NAMES:
        return None
    return normalized


def _row_hash(row: pd.Series) -> str:
    concat = "|".join(
        [
            str(row.get("restaurant_name", "")),
            str(row.get("location", "")),
            str(row.get("cuisine", "")),
            str(row.get("estimated_cost", "")),
            str(row.get("rating", "")),
        ]
    )
    return hashlib.sha256(concat.encode("utf-8")).hexdigest()[:16]


def _validate_required_columns(mapping: Dict[str, str]) -> None:
    missing = [c for c in REQUIRED_CANONICAL_COLUMNS if c not in mapping]
    if missing:
        raise ValueError(
            "Dataset schema is missing required logical fields: "
            + ", ".join(missing)
            + ". Update _build_column_mapping() candidate aliases."
        )


def load_hf_dataset_to_df(dataset_id: str, split: str) -> pd.DataFrame:
    ds = load_dataset(dataset_id, split=split)
    return ds.to_pandas()


def preprocess(df_raw: pd.DataFrame) -> Tuple[pd.DataFrame, Dict[str, int], Dict[str, str]]:
    mapping = _build_column_mapping(df_raw)
    _validate_required_columns(mapping)

    standardized = pd.DataFrame(
        {
            "restaurant_name": df_raw[mapping["restaurant_name"]].map(_normalize_name),
            "location": df_raw[mapping["location"]].map(_normalize_location),
            "cuisine": df_raw[mapping["cuisine"]].map(_normalize_cuisine),
            "estimated_cost": df_raw[mapping["estimated_cost"]].map(_extract_numeric),
            "rating": df_raw[mapping["rating"]].map(_extract_numeric),
        }
    )

    metrics = {
        "rows_raw": int(len(standardized)),
        "rows_missing_name_removed": int(standardized["restaurant_name"].isna().sum()),
    }

    filtered = standardized.dropna(subset=["restaurant_name"]).copy()
    filtered = filtered[
        (filtered["rating"].isna()) | ((filtered["rating"] >= 0.0) & (filtered["rating"] <= 5.0))
    ].copy()
    filtered = filtered[
        (filtered["estimated_cost"].isna()) | (filtered["estimated_cost"] >= 0.0)
    ].copy()

    filtered["row_hash"] = filtered.apply(_row_hash, axis=1)

    before_drop_dupes = len(filtered)
    filtered = filtered.drop_duplicates(subset=["restaurant_name", "location", "cuisine"], keep="first")
    metrics["rows_deduplicated"] = int(before_drop_dupes - len(filtered))
    metrics["rows_processed"] = int(len(filtered))

    null_counts = filtered.isna().sum().to_dict()
    for column_name, count in null_counts.items():
        metrics[f"null_{column_name}"] = int(count)

    return filtered.reset_index(drop=True), metrics, mapping


def write_schema_doc(path: Path, column_mapping: Dict[str, str], processed_df: pd.DataFrame) -> None:
    dtype_map = {col: str(dtype) for col, dtype in processed_df.dtypes.items()}
    lines = [
        "# Phase 1 Data Dictionary",
        "",
        "## Source-to-Canonical Mapping",
        "",
    ]
    for canonical, source in column_mapping.items():
        lines.append(f"- `{canonical}` <= `{source}`")
    lines.extend(["", "## Canonical Schema", ""])
    for col in processed_df.columns:
        lines.append(f"- `{col}` ({dtype_map[col]})")
    path.write_text("\n".join(lines), encoding="utf-8")


def ensure_dirs(output_root: Path) -> RunArtifacts:
    raw_dir = output_root / "raw"
    processed_dir = output_root / "processed"
    dict_dir = output_root / "dictionary"
    raw_dir.mkdir(parents=True, exist_ok=True)
    processed_dir.mkdir(parents=True, exist_ok=True)
    dict_dir.mkdir(parents=True, exist_ok=True)
    return RunArtifacts(
        raw_csv_path=raw_dir / "zomato_raw_latest.csv",
        processed_parquet_path=processed_dir / "zomato_processed_latest.parquet",
        schema_doc_path=dict_dir / "data_dictionary.md",
        metrics_path=processed_dir / "run_metrics_latest.json",
    )


def write_versioned_copies(artifacts: RunArtifacts, output_root: Path, snapshot_id: str) -> None:
    versioned_raw = output_root / "raw" / f"zomato_raw_{snapshot_id}.csv"
    versioned_processed = output_root / "processed" / f"zomato_processed_{snapshot_id}.parquet"
    versioned_metrics = output_root / "processed" / f"run_metrics_{snapshot_id}.json"
    versioned_schema = output_root / "dictionary" / f"data_dictionary_{snapshot_id}.md"

    versioned_raw.write_bytes(artifacts.raw_csv_path.read_bytes())
    versioned_processed.write_bytes(artifacts.processed_parquet_path.read_bytes())
    versioned_metrics.write_bytes(artifacts.metrics_path.read_bytes())
    versioned_schema.write_bytes(artifacts.schema_doc_path.read_bytes())


def main() -> None:
    args = parse_args()
    output_root = Path(args.output_root).resolve()
    artifacts = ensure_dirs(output_root)

    df_raw = load_hf_dataset_to_df(args.dataset_id, args.split)
    df_raw.to_csv(artifacts.raw_csv_path, index=False)

    df_processed, metrics, mapping = preprocess(df_raw)
    df_processed.to_parquet(artifacts.processed_parquet_path, index=False)

    write_schema_doc(artifacts.schema_doc_path, mapping, df_processed)
    artifacts.metrics_path.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    write_versioned_copies(artifacts, output_root, args.snapshot_id)

    print("Phase 1 pipeline completed.")
    print(f"Raw rows: {metrics['rows_raw']}")
    print(f"Processed rows: {metrics['rows_processed']}")
    print(f"Artifacts written under: {output_root}")


if __name__ == "__main__":
    main()
