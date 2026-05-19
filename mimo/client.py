"""
Typed HTTP client for the Xiaomi MiMo Open Platform.

The MiMo Open Platform exposes an OpenAI-compatible Chat Completions
endpoint plus MiMo-specific extensions (reasoning, multimodal parts, TTS).

This module wraps the raw HTTP layer with:

- a small `MimoClient` class (sync, requests-based),
- typed dataclasses for request / response shapes,
- explicit error handling with `MimoError`.

Usage:

    from mimo.client import MimoClient

    client = MimoClient.from_env()
    answer = client.ask("Refactor utils.py into smaller modules")
    print(answer)
"""

from __future__ import annotations

import base64
import json
import os
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Optional

import requests

DEFAULT_BASE_URL = "https://api.mimo.xiaomi.com/v1"
DEFAULT_MODEL = "mimo-v2.5"
DEFAULT_TIMEOUT = 60


class MimoError(RuntimeError):
    """Raised when the MiMo API returns an error response."""


@dataclass
class ChatMessage:
    role: str
    content: Any  # str or list[dict] for multimodal

    def to_dict(self) -> dict:
        return {"role": self.role, "content": self.content}


@dataclass
class ChatResponse:
    text: str
    model: str
    usage: dict = field(default_factory=dict)
    raw: dict = field(default_factory=dict)


@dataclass
class MimoClient:
    """Lightweight sync client for the MiMo Open Platform."""

    api_key: str
    base_url: str = DEFAULT_BASE_URL
    model: str = DEFAULT_MODEL
    timeout: int = DEFAULT_TIMEOUT

    @classmethod
    def from_env(cls) -> "MimoClient":
        """Load credentials from environment variables.

        Required:
            MIMO_API_KEY

        Optional:
            MIMO_BASE_URL (default: ``https://api.mimo.xiaomi.com/v1``)
            MIMO_MODEL    (default: ``mimo-v2.5``)
            MIMO_TIMEOUT  (default: ``60``)
        """
        api_key = os.environ.get("MIMO_API_KEY", "").strip()
        if not api_key:
            raise MimoError("MIMO_API_KEY is not set")
        return cls(
            api_key=api_key,
            base_url=os.environ.get("MIMO_BASE_URL", DEFAULT_BASE_URL).rstrip("/"),
            model=os.environ.get("MIMO_MODEL", DEFAULT_MODEL),
            timeout=int(os.environ.get("MIMO_TIMEOUT", DEFAULT_TIMEOUT)),
        )

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def ask(
        self,
        prompt: str,
        *,
        system: Optional[str] = None,
        image_path: Optional[str | Path] = None,
        temperature: float = 0.4,
        max_tokens: int = 1024,
    ) -> str:
        """Run a single prompt and return the assistant text reply.

        ``image_path`` enables MiMo's multimodal mode by attaching a base64
        encoded image alongside the prompt.
        """
        messages: list[ChatMessage] = []
        if system:
            messages.append(ChatMessage("system", system))

        if image_path:
            content = [
                {"type": "text", "text": prompt},
                {
                    "type": "image_url",
                    "image_url": {"url": _encode_image(Path(image_path))},
                },
            ]
            messages.append(ChatMessage("user", content))
        else:
            messages.append(ChatMessage("user", prompt))

        response = self.chat(
            messages, temperature=temperature, max_tokens=max_tokens
        )
        return response.text

    def chat(
        self,
        messages: Iterable[ChatMessage],
        *,
        temperature: float = 0.4,
        max_tokens: int = 1024,
        extra: Optional[dict] = None,
    ) -> ChatResponse:
        """Low-level chat completion call. Returns the full structured response."""
        payload = {
            "model": self.model,
            "messages": [m.to_dict() for m in messages],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        if extra:
            payload.update(extra)

        url = f"{self.base_url}/chat/completions"
        data = self._post(url, payload)

        try:
            text = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError) as exc:
            raise MimoError(f"Unexpected MiMo response: {data}") from exc

        return ChatResponse(
            text=text,
            model=data.get("model", self.model),
            usage=data.get("usage", {}),
            raw=data,
        )

    def tts(self, text: str, *, voice: str = "default", out_path: str | Path) -> Path:
        """Synthesize speech via MiMo TTS and write the audio to ``out_path``."""
        url = f"{self.base_url}/audio/speech"
        payload = {"model": "mimo-tts", "input": text, "voice": voice}
        out = Path(out_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        with requests.post(
            url,
            json=payload,
            headers=self._headers(),
            timeout=self.timeout,
            stream=True,
        ) as resp:
            _raise_for_status(resp)
            with out.open("wb") as fh:
                for chunk in resp.iter_content(chunk_size=8192):
                    if chunk:
                        fh.write(chunk)
        return out

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _headers(self) -> dict:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "User-Agent": "mimo-agent-stack/0.1 (+https://github.com/gameover1212001-crypto/mimo-api-template)",
        }

    def _post(self, url: str, payload: dict, *, retries: int = 2) -> dict:
        last_err: Optional[Exception] = None
        for attempt in range(retries + 1):
            try:
                resp = requests.post(
                    url,
                    headers=self._headers(),
                    data=json.dumps(payload),
                    timeout=self.timeout,
                )
                _raise_for_status(resp)
                return resp.json()
            except (requests.RequestException, MimoError) as exc:
                last_err = exc
                if attempt == retries:
                    break
                time.sleep(1.5 * (attempt + 1))
        raise MimoError(f"MiMo request failed after {retries + 1} attempts: {last_err}")


def _encode_image(path: Path) -> str:
    """Return a ``data:image/...;base64,...`` URL for a local image."""
    if not path.exists():
        raise MimoError(f"Image not found: {path}")
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    encoded = base64.b64encode(path.read_bytes()).decode()
    return f"data:{mime};base64,{encoded}"


def _raise_for_status(resp: "requests.Response") -> None:
    if resp.status_code >= 400:
        try:
            detail = resp.json()
        except Exception:  # noqa: BLE001
            detail = resp.text
        raise MimoError(f"MiMo HTTP {resp.status_code}: {detail}")
