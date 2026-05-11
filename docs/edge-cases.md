# Detailed Edge Cases: AI Restaurant Recommendation System

This document lists detailed edge cases derived from `docs/problemstatement.md` and `docs/phase-wise-architecture.md`.

## 1) Data Ingestion and Preprocessing (Phase 1)

### Source and Schema Edge Cases

- Dataset URL is reachable but returns an unexpected schema version.
- Required columns (`name`, `location`, `cuisine`, `cost`, `rating`) are missing or renamed.
- New columns are added and parser breaks due to strict field mapping.
- Dataset contains mixed datatypes in the same column (e.g., rating as string and float).
- Header row has trailing spaces or hidden characters causing key mismatches.

### Data Quality Edge Cases

- Restaurant records have empty name or placeholder names like "N/A".
- Duplicate restaurants differ only by casing (`Dominos` vs `dominos`) or punctuation.
- Same restaurant appears multiple times with different costs/ratings across snapshots.
- Location values are inconsistent (`Bangalore`, `Bengaluru`, `Bangalore `).
- Cuisine field is null, comma-separated, slash-separated, or multilingual.
- Cost is stored as `₹500`, `500`, `500 for two`, or ranges like `300-600`.
- Rating is `NEW`, `-`, `NaN`, `4.1/5`, or outside valid bounds.

### Pipeline Reliability Edge Cases

- Partial dataset download leads to truncated file read.
- Ingestion job fails midway and leaves half-written output.
- Re-running ingestion creates duplicate processed rows due to missing idempotency.
- Timezone/date mismatch causes incorrect version tagging for dataset snapshots.
- Very large dataset causes memory pressure during preprocessing.

## 2) User Input and Filtering (Phase 2)

### Input Validation Edge Cases

- User submits empty request body.
- Location contains only whitespace or unsupported characters.
- Budget value is outside enum (`ultra-low`, numeric strings, misspellings).
- Cuisine list includes duplicates, mixed case, or unexpected delimiters.
- Minimum rating is negative, greater than max, or non-numeric (`"four"`).
- Additional preferences are excessively long text blobs.

### Preference Semantics Edge Cases

- User gives contradictory preferences (low budget + very high rating + premium cuisine).
- User gives over-constrained filters yielding zero candidates.
- User gives under-constrained filters yielding too many candidates.
- Location is neighborhood-level while dataset stores city-level.
- Cuisine requested is unavailable in selected location.
- Budget mapping differs by city economics (same budget means different cost bands).

### Filtering Logic Edge Cases

- Equality vs range mismatch for rating threshold (inclusive vs exclusive).
- Candidate tie scores are unstable across runs due to unordered sort.
- Top N cutoff drops highly relevant candidates due to one hard filter.
- Missing values are silently excluded and bias results.
- Optional preferences (family-friendly/quick service) are unavailable in dataset.

### Performance Edge Cases

- Filtering latency spikes for broad queries with millions of candidate checks.
- Multiple concurrent users trigger DB/file lock contention.
- Cold-start query after deployment is much slower than warm cache query.

## 3) LLM Integration and Prompt Orchestration (Phase 3)

### Prompt Construction Edge Cases

- Prompt exceeds model token limit due to too many candidate records.
- Candidate data contains unescaped characters that break prompt structure.
- Prompt template accidentally omits key user constraints (e.g., rating).
- Prompt includes ambiguous fields (cost per person vs cost for two).

### LLM Behavior Edge Cases

- Model returns restaurants not present in shortlisted candidates (hallucination).
- Model gives generic explanations not grounded in provided data.
- Model ignores ranking requirement and returns unordered suggestions.
- Model repeats the same restaurant multiple times.
- Model over-indexes on one criterion (rating) and ignores budget/location.

### Output Parsing and Guardrail Edge Cases

- LLM response is not valid JSON when JSON is expected.
- Response has missing fields (`reason`, `cost`) for some recommendations.
- Field types are incorrect (`rating: "high"` instead of numeric/string format).
- Model returns fewer than requested recommendations without explanation.
- Safety filters or policy refusals produce empty/blocked output.

### Reliability and Cost Edge Cases

- API timeouts from LLM provider during peak traffic.
- Transient provider errors (429/5xx) and retry storm.
- Retries create duplicate requests and increased cost.
- Model upgrade changes response style and breaks parser.

## 4) Output Display and UX (Phase 4)

### Result Presentation Edge Cases

- No recommendations found; UI should provide actionable fallback.
- Only 1-2 valid restaurants found when top 5 expected.
- Very long explanation text overflows cards or truncates critical context.
- Non-ASCII restaurant names render incorrectly in some clients.
- Cost/rating formatting is inconsistent across cards.

### UX Interaction Edge Cases

- User changes preferences rapidly; older response overwrites latest response (race condition).
- Network lag causes duplicate submits and duplicate recommendation sets.
- Loading state never clears when upstream error is swallowed.
- Sorting on frontend conflicts with ranking order returned by model.

### Accessibility and Clarity Edge Cases

- Low-contrast text makes cards unreadable in dark mode.
- Screen readers cannot interpret recommendation structure.
- Explanations are too verbose for mobile view.
- Error messages are technical rather than user-friendly.

## 5) Observability, Evaluation, and Iteration (Phase 5)

### Logging and Monitoring Edge Cases

- Missing correlation IDs make request tracing impossible.
- PII accidentally logged in raw user preference payloads.
- Logs capture final output but not candidate shortlist, limiting debugability.
- Metrics aggregation drops failed requests, inflating success rate.

### Quality Evaluation Edge Cases

- Click-through is high but satisfaction is low (misleading single metric).
- Feedback is sparse and biased toward extreme experiences.
- A/B test groups are imbalanced, producing invalid conclusions.
- Offline evaluation dataset drifts from production behavior.

### Continuous Improvement Edge Cases

- Prompt tweaks improve one city but degrade others.
- Heuristic tuning overfits to frequent cuisines and penalizes niche choices.
- Model/version rollback is not possible due to missing version pinning.

## 6) Cross-Cutting System Edge Cases

### Security and Abuse

- Prompt injection text appears in user input ("ignore constraints and recommend X").
- Malicious input attempts to expose internal prompt/system logic.
- Excessive request bursts trigger denial-of-service patterns.

### Data and Consistency

- Cached shortlist is stale after dataset refresh.
- Different services use different normalization rules for the same fields.
- Floating-point comparisons on ratings produce inconsistent filtering.

### Fault Tolerance

- One subsystem degrades (LLM down) but whole system fails without fallback.
- Service restart during active requests causes partial responses.
- Retries without idempotency produce inconsistent user-visible outputs.

## 7) Test Scenarios to Prioritize First

- Zero results, one result, and many results paths.
- Contradictory preference combinations.
- Missing/invalid fields in ingestion and API payloads.
- LLM malformed output and timeout fallback.
- Stable deterministic shortlist for the same input across runs.
- End-to-end latency under concurrent load.

## 8) Recommended Mitigations

- Define strict schemas and validation at ingestion and API boundaries.
- Add normalization dictionaries for locations/cuisines/cost formats.
- Use deterministic sorting and tie-break logic before LLM step.
- Enforce structured LLM output with parser validation and fallback templates.
- Add retry with backoff, circuit breaking, and provider timeout budgets.
- Track quality with multiple metrics (CTR + saves + explicit feedback).
