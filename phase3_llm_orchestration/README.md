# Phase 3: LLM Integration and Prompt Orchestration

This folder implements Phase 3 from `docs/phase-wise-architecture.md`.

## What This Phase Covers

- Prompt builder with a versioned template (`v1`)
- OpenAI-compatible LLM adapter
- Structured response parser with guardrails
- Deterministic fallback when model calls fail or timeout
- API endpoint returning stable recommendation schema

## Folder Structure

- `src/phase3_llm_orchestration/prompts/v1.md` - prompt template
- `src/phase3_llm_orchestration/prompt_builder.py` - prompt generation logic
- `src/phase3_llm_orchestration/llm_client.py` - LLM client adapter
- `src/phase3_llm_orchestration/parser.py` - JSON parsing and validation guardrails
- `src/phase3_llm_orchestration/service.py` - orchestration and fallback strategy
- `src/phase3_llm_orchestration/app.py` - FastAPI app (`/health`, `/recommend`)
- `tests/test_service.py` - LLM path and fallback tests

## Environment Variables

This service auto-loads `.env` from the `phase3_llm_orchestration` folder.

- `GROQ_API_KEY` - required for Groq calls
- `PHASE3_LLM_BASE_URL` - optional endpoint override (default: `https://api.groq.com/openai/v1`)
- `PHASE3_LLM_MODEL` - optional model override (default: `llama-3.3-70b-versatile`)
- `PHASE3_LLM_TIMEOUT_SECONDS` - request timeout (default: `12`)

Example `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
PHASE3_LLM_MODEL=llama-3.3-70b-versatile
```

## Quick Start

```bash
cd "phase3_llm_orchestration"
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export PYTHONPATH=src
uvicorn phase3_llm_orchestration.app:app --reload
```

## Sample Request

```json
{
  "user_preferences": {
    "location": "Bangalore",
    "budget": "medium",
    "cuisines": ["Italian", "Chinese"],
    "minimum_rating": 4.0,
    "additional_preferences": ["quick service"]
  },
  "top_n": 3,
  "candidates": [
    {
      "restaurant_name": "Cafe Roma",
      "location": "Bangalore",
      "cuisine": "Italian",
      "estimated_cost": 900,
      "rating": 4.3,
      "shortlist_score": 0.82,
      "score_breakdown": {
        "location_component": 1.0,
        "cuisine_component": 1.0
      }
    }
  ]
}
```

## Phase 3 Exit Criteria Mapping

- **Prompt template with candidate context** -> `prompt_builder.py` + `prompts/v1.md`
- **Model ranks candidates with reasons** -> `service.py` LLM path
- **Enforced structured output** -> `parser.py` strict JSON + guardrails
- **Fallback for failures/timeouts** -> deterministic fallback strategy in `service.py`

