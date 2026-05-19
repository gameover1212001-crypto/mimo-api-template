"""Unit tests for mimo.client. No real network calls."""

from __future__ import annotations

import json
from unittest.mock import patch

import pytest

from mimo.client import ChatMessage, MimoClient, MimoError


def _fake_response(status: int, payload: dict | str):
    class _Resp:
        status_code = status

        def json(self) -> dict:
            if isinstance(payload, dict):
                return payload
            raise ValueError("not json")

        @property
        def text(self) -> str:
            return payload if isinstance(payload, str) else json.dumps(payload)

        def iter_content(self, chunk_size: int = 8192):
            yield b""

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    return _Resp()


def test_from_env_requires_key(monkeypatch):
    monkeypatch.delenv("MIMO_API_KEY", raising=False)
    with pytest.raises(MimoError):
        MimoClient.from_env()


def test_chat_extracts_text(monkeypatch):
    monkeypatch.setenv("MIMO_API_KEY", "test-key")
    client = MimoClient.from_env()

    payload = {
        "model": "mimo-v2.5",
        "choices": [{"message": {"role": "assistant", "content": "hello"}}],
        "usage": {"total_tokens": 12},
    }

    with patch("mimo.client.requests.post", return_value=_fake_response(200, payload)):
        resp = client.chat([ChatMessage("user", "hi")])

    assert resp.text == "hello"
    assert resp.usage["total_tokens"] == 12


def test_chat_raises_on_http_error(monkeypatch):
    monkeypatch.setenv("MIMO_API_KEY", "test-key")
    client = MimoClient.from_env()

    with patch(
        "mimo.client.requests.post",
        return_value=_fake_response(500, {"error": "boom"}),
    ):
        with pytest.raises(MimoError):
            client.chat([ChatMessage("user", "hi")])
