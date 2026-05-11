# Phase-Wise Architecture: AI Restaurant Recommendation System

This document translates the problem statement into an implementation-ready, phase-wise architecture.

## Architecture Overview

The system is organized into layered components:

- **Presentation Layer**: Web or mobile UI for preference input and recommendation display.
- **Application Layer**: API service that orchestrates filtering, prompt creation, and response formatting.
- **Data Layer**: Preprocessed restaurant dataset and optional cache/store for faster retrieval.
- **Intelligence Layer**: LLM-based ranking and explanation engine.
- **Observability Layer**: Logging, metrics, and quality feedback tracking.

## High-Level Data Flow

1. User submits preferences (location, budget, cuisine, rating, extras).
2. API validates input and normalizes values.
3. Candidate restaurants are filtered from structured dataset.
4. Top candidates are passed to prompt builder.
5. LLM ranks and explains recommendations.
6. API formats response and returns top results to UI.
7. Interaction and quality metrics are logged for monitoring and iteration.

---

## Phase 1: Foundation and Dataset Pipeline

### Goal

Establish reliable data ingestion and preprocessing from the Zomato dataset.

### Core Components

- Dataset loader (Hugging Face source integration)
- Data cleaning module
- Feature extraction module
- Storage format (CSV/Parquet/SQLite)

### Key Tasks

- Load raw dataset from source.
- Remove duplicates and invalid records.
- Normalize key fields (location names, cost values, rating formats).
- Create a compact schema for recommendation use.

### Deliverables

- Versioned clean dataset.
- Data dictionary/schema document.
- Re-runnable ingestion script.

### Exit Criteria

- Pipeline runs end-to-end without manual edits.
- Mandatory fields are complete for most records.

---

## Phase 2: User Preference and Filtering Service

### Goal

Build the rule-based shortlist engine that narrows down candidates before LLM reasoning.

### Core Components

- Input validation layer
- Preference normalization utilities
- Candidate filtering and scoring module

### Key Tasks

- Define API payload for user preferences.
- Implement filters for location, budget, cuisine, and minimum rating.
- Add optional constraints (family-friendly, quick service if available).
- Return top N candidate restaurants for LLM stage.

### Deliverables

- Working preference API endpoint.
- Deterministic shortlist output for test cases.
- Unit tests for filter logic.

### Exit Criteria

- Candidate retrieval latency is acceptable.
- Filter outputs are accurate and reproducible.

---

## Phase 3: LLM Integration and Prompt Orchestration

### Goal

Add LLM-driven ranking and explainability on top of shortlisted candidates.

### Core Components

- Prompt builder
- LLM client adapter
- Response parser and guardrails

### Key Tasks

- Define prompt template with candidate context and user preferences.
- Instruct model to rank candidates with reasons.
- Enforce output format (structured JSON or strict text sections).
- Add fallbacks for model failures/timeouts.

### Deliverables

- Prompt templates (versioned).
- LLM integration service.
- Stable structured recommendation response format.

### Exit Criteria

- Recommendations are coherent and personalized.
- Explanations are grounded in candidate data.

---

## Phase 3.5: Backend Service Consolidation

### Goal

Create a production-ready backend that combines Phase 2 filtering and Phase 3 LLM ranking behind stable APIs.

### Core Components

- Unified recommendation orchestrator API
- Service-level configuration and secrets management
- Error handling, retries, and response contracts

### Key Tasks

- Add a single endpoint (`POST /recommendations`) that runs filtering + LLM ranking in one request.
- Keep internal phase APIs (`/shortlist`, `/recommend`) for debugging and modular testing.
- Define and version request/response schemas shared with frontend.
- Add timeout budgets and fallback behavior (deterministic shortlist ranking if LLM fails).
- Add environment profiles (`dev`, `staging`, `prod`) with clear variable naming.

### Deliverables

- Backend API contract document with request/response examples.
- Unified service entrypoint and routing map.
- Integration tests covering full request flow.

### Exit Criteria

- Frontend can call one backend endpoint to complete recommendation flow.
- Backend responses are consistent across success, fallback, and validation-error paths.

---

## Phase 4: Frontend Experience and API Integration

### Goal

Deliver a production-ready frontend that integrates with the unified backend and provides a clear recommendation experience.

### Core Components

- Search and preference input UI
- Recommendations UI with result cards and sorting controls
- Error/loading/empty-state UX
- Frontend API client and state management

### Key Tasks

- Build preference form (location, budget, cuisines, rating, optional constraints).
- Integrate frontend API client with backend `POST /recommendations`.
- Display top recommendations with name, cuisine, rating, cost, and explanation.
- Add loading and failure states.
- Add optional "why not this option" summaries or alternatives.
- Add request tracing ID display for easier debugging across frontend and backend logs.

### UI Mockups (Google Stitch)

See `google-stitch-ui-prompt.md`.

### Deliverables

- Functional frontend connected to backend recommendation endpoint.
- Shared typed schema (or interface definitions) used by backend and frontend.
- UX states for validation errors, backend errors, and no-result outcomes.

### Exit Criteria

- Users can complete the full flow with no ambiguity.
- Recommendation cards are readable and actionable.
- Frontend handles slow/failure cases gracefully without broken states.

---

## Phase 5: Observability, Evaluation, and Iteration

### Goal

Measure quality and continuously improve recommendation relevance.

### Core Components

- Logging and tracing
- Quality metrics dashboard
- Feedback capture loop

### Key Tasks

- Log query context, shortlisted items, and final recommendations.
- Track latency and model cost per request.
- Define relevance metrics (click-through, save rate, user feedback).
- Iterate on prompt strategy and shortlist heuristics.

### Deliverables

- Monitoring dashboards/log views.
- Evaluation report with baseline and improved versions.
- Improvement backlog for next releases.

### Exit Criteria

- System quality is measurable and improving.
- Operational reliability is stable under expected usage.

---

## Suggested Tech Stack (Reference)

- **Backend**: Python (FastAPI/Flask)
- **Data Processing**: Pandas
- **Storage**: SQLite or Parquet files
- **LLM Integration**: OpenAI-compatible API client
- **Frontend**: Streamlit, React, or lightweight web UI
- **Monitoring**: Structured logs + basic metrics dashboard

## Milestone Plan (Example)

- **Week 1**: Phase 1 complete
- **Week 2**: Phase 2 complete
- **Week 3**: Phase 3 complete
- **Week 4**: Phase 4 complete
- **Week 5**: Phase 5 baseline + iteration

