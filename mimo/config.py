from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    base_url: str
    api_key: str
    timeout: float

    @classmethod
    def from_env(cls) -> "Settings":
        base_url = os.getenv("API_BASE_URL", "").rstrip("/")
        api_key = os.getenv("API_KEY", "")
        timeout = float(os.getenv("TIMEOUT_SECONDS", "20"))
        if not base_url:
            raise RuntimeError("API_BASE_URL is required")
        return cls(base_url=base_url, api_key=api_key, timeout=timeout)
