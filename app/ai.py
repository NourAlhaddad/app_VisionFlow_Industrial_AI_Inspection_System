from typing import Any

import httpx


class AIProvider:
    def describe(self, image_path: str, context: dict[str, Any]) -> str:
        raise NotImplementedError


class OllamaVisionProvider(AIProvider):
    def __init__(self, base_url: str, model: str):
        self.base_url = base_url.rstrip("/")
        self.model = model

    def describe(self, image_path: str, context: dict[str, Any]) -> str:
        # Ollama can be enabled by implementing base64 image upload against /api/generate.
        prompt = (
            "Describe visible inspection findings without making the pass/fail decision. "
            f"Verified context: {context}"
        )
        try:
            response = httpx.post(
                f"{self.base_url}/api/generate",
                json={"model": self.model, "prompt": prompt, "stream": False},
                timeout=10.0,
            )
            response.raise_for_status()
            return response.json().get("response", "No AI description returned.")
        except (httpx.HTTPError, ValueError):
            return "AI unavailable: Ollama could not be reached. Inspection decisions remain rule-based."
