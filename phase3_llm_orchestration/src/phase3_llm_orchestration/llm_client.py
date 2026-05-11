from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


def _load_env_files() -> None:
    phase3_root = Path(__file__).resolve().parents[2]
    project_root = phase3_root.parent
    env_paths = [
        phase3_root / ".env",
        project_root / "phase2_filtering_service" / "phase3_llm_orchestration" / ".env",
    ]
    for env_path in env_paths:
        if env_path.exists():
            load_dotenv(dotenv_path=env_path, override=False)


_load_env_files()


@dataclass
class LLMResult:
    text: str
    model: str


class LLMClientAdapter:
    def __init__(
        self,
        model: str | None = None,
        timeout_seconds: float | None = None,
    ) -> None:
        self.model = model or os.getenv("PHASE3_LLM_MODEL", "llama-3.3-70b-versatile")
        timeout = timeout_seconds or float(os.getenv("PHASE3_LLM_TIMEOUT_SECONDS", "12"))
        api_key = os.getenv("GROQ_API_KEY") or os.getenv("OPENAI_API_KEY")
        base_url = os.getenv("PHASE3_LLM_BASE_URL", "https://api.groq.com/openai/v1")
        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url,
            timeout=timeout,
        )

    def complete(self, prompt: str) -> LLMResult:
        response = self.client.responses.create(
            model=self.model,
            input=[
                {
                    "role": "system",
                    "content": [
                        {
                            "type": "input_text",
                            "text": "You return strict JSON output only.",
                        }
                    ],
                },
                {"role": "user", "content": [{"type": "input_text", "text": prompt}]},
            ],
        )
        return LLMResult(text=response.output_text.strip(), model=self.model)

