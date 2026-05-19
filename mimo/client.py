from __future__ import annotations

from typing import Any, Mapping
import httpx

from .config import Settings


class ApiClient:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or Settings.from_env()
        headers = {
            "Accept": "application/json",
            "User-Agent": "mimo-api-template/0.1",
        }
        if self.settings.api_key:
            headers["Authorization"] = f"Bearer {self.settings.api_key}"
        self._client = httpx.Client(
            base_url=self.settings.base_url,
            timeout=self.settings.timeout,
            headers=headers,
        )

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "ApiClient":
        return self

    def __exit__(self, *exc) -> None:
        self.close()

    def get(self, path: str, params: Mapping[str, Any] | None = None) -> httpx.Response:
        return self._client.get(path, params=params)

    def post(self, path: str, json: Any | None = None) -> httpx.Response:
        return self._client.post(path, json=json)

    # Examples — adjust to actual API surface
    def ping(self) -> dict:
        r = self.get("/ping")
        r.raise_for_status()
        return r.json()

    def submit(self, payload: dict) -> dict:
        r = self.post("/submit", json=payload)
        r.raise_for_status()
        return r.json()
