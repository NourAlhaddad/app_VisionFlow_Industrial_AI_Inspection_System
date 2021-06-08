from typing import Any

import httpx


class ExternalAPIClient:
    def __init__(self, url: str = "", api_key: str = ""):
        self.url = url
        self.api_key = api_key

    def submit(self, payload: dict[str, Any]) -> tuple[bool, str]:
        if not self.url:
            return False, "not_configured"
        headers = {"Authorization": f"Bearer {self.api_key}"} if self.api_key else {}
        try:
            response = httpx.post(self.url, json=payload, headers=headers, timeout=10.0)
            response.raise_for_status()
            return True, f"http_{response.status_code}"
        except httpx.HTTPError as exc:
            return False, f"error: {exc}"
