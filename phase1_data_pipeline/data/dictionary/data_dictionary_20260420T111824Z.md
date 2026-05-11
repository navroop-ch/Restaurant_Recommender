# Phase 1 Data Dictionary

## Source-to-Canonical Mapping

- `restaurant_name` <= `name`
- `location` <= `location`
- `cuisine` <= `cuisines`
- `estimated_cost` <= `approx_cost(for two people)`
- `rating` <= `rate`

## Canonical Schema

- `restaurant_name` (str)
- `location` (str)
- `cuisine` (str)
- `estimated_cost` (float64)
- `rating` (float64)
- `row_hash` (str)