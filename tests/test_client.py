from mimo.config import Settings


def test_settings_from_env(monkeypatch):
    monkeypatch.setenv("API_BASE_URL", "https://api.example.com")
    monkeypatch.setenv("API_KEY", "test")
    monkeypatch.setenv("TIMEOUT_SECONDS", "5")
    s = Settings.from_env()
    assert s.base_url == "https://api.example.com"
    assert s.api_key == "test"
    assert s.timeout == 5.0
