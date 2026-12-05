"""Tests for multi-provider AI fallback router (OpenAI -> Groq -> Gemini -> OpenRouter) and free Edge-TTS."""
import pytest
import ai_provider
from ai_hint import NoApiKey


def test_no_keys_raises_no_api_key(monkeypatch):
    for k in ("OPENAI_API_KEY", "GROQ_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY", "OPENROUTER_API_KEY"):
        monkeypatch.delenv(k, raising=False)
    assert ai_provider.has_any_chat_key() is False
    with pytest.raises(NoApiKey):
        ai_provider.chat_completion("sys", "user")


def test_chat_fallback_order_on_429(monkeypatch):
    for k in ("OPENAI_API_KEY", "GROQ_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY", "OPENROUTER_API_KEY"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "sk-openai-test")
    monkeypatch.setenv("GROQ_API_KEY", "gsk-groq-test")
    monkeypatch.setenv("GEMINI_API_KEY", "gem-test")

    calls = []

    class FakeResp:
        def __init__(self, text):
            self.choices = [type("C", (), {"message": type("M", (), {"content": text})()})()]

    class FakeCompletions:
        def __init__(self, base_url):
            self.base_url = base_url

        def create(self, **kwargs):
            calls.append((self.base_url, kwargs["model"]))
            if self.base_url is None:
                raise RuntimeError("429 You have no credits remaining")
            if "groq.com" in self.base_url:
                return FakeResp('```json\n{"ok": true}\n```')
            return FakeResp('{"fallback": "gemini"}')

    class FakeOpenAI:
        def __init__(self, api_key=None, base_url=None, **kwargs):
            self.chat = type("Chat", (), {"completions": FakeCompletions(base_url)})()

    import openai
    monkeypatch.setattr(openai, "OpenAI", FakeOpenAI)

    out = ai_provider.chat_completion("sys", "usr", json_mode=True)
    assert out == '{"ok": true}'
    assert len(calls) == 2
    assert calls[0][0] is None  # tried OpenAI first
    assert "groq.com" in calls[1][0]  # fell back to Groq


def test_transcribe_fallback_to_groq(monkeypatch):
    for k in ("OPENAI_API_KEY", "GROQ_API_KEY"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "sk-openai-test")
    monkeypatch.setenv("GROQ_API_KEY", "gsk-groq-test")

    tried = []

    class FakeTranscriptions:
        def __init__(self, base_url):
            self.base_url = base_url

        def create(self, **kwargs):
            tried.append((self.base_url, kwargs["model"]))
            if self.base_url is None:
                raise RuntimeError("429 quota exceeded")
            return type("R", (), {"text": "Hello from Groq Whisper"})()

    class FakeOpenAI:
        def __init__(self, api_key=None, base_url=None, **kwargs):
            self.audio = type("Audio", (), {"transcriptions": FakeTranscriptions(base_url)})()

    import openai
    monkeypatch.setattr(openai, "OpenAI", FakeOpenAI)

    text = ai_provider.transcribe_audio(b"RIFF...", "speech.webm")
    assert text == "Hello from Groq Whisper"
    assert tried[0] == (None, "whisper-1")
    assert tried[1] == ("https://api.groq.com/openai/v1", "whisper-large-v3-turbo")


def test_tts_falls_back_to_edge_tts_when_no_openai(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setattr(ai_provider, "edge_tts_bytes", lambda v, t: b"ID3-EDGE-" + v.encode())
    out = ai_provider.synthesize_tts("onyx", "Test sentence")
    assert out == b"ID3-EDGE-onyx"


def test_pollinations_zero_key_fallback_on_provider_error(monkeypatch):
    for k in ("OPENAI_API_KEY", "GROQ_API_KEY", "GEMINI_API_KEY", "GOOGLE_API_KEY", "OPENROUTER_API_KEY"):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setenv("OPENAI_API_KEY", "sk-fail")
    monkeypatch.setenv("ENABLE_POLLINATIONS_FALLBACK", "1")

    class FailCompletions:
        def create(self, **kwargs):
            raise RuntimeError("429 quota")

    class FailOpenAI:
        def __init__(self, **kwargs):
            self.chat = type("Chat", (), {"completions": FailCompletions()})()

    import openai
    monkeypatch.setattr(openai, "OpenAI", FailOpenAI)
    monkeypatch.setattr(ai_provider, "_pollinations_chat", lambda s, u, j, t: '{"level":"B2","ok":true}')

    out = ai_provider.chat_completion("sys", "usr", json_mode=True)
    assert out == '{"level":"B2","ok":true}'
