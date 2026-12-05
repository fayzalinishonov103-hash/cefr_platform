"""Multi-provider AI router with automatic free fallbacks (OpenAI -> Groq -> Gemini -> OpenRouter)
and zero-cost Microsoft Edge-TTS voice synthesis.
"""
import asyncio
import logging
import os
import tempfile
from pathlib import Path

log = logging.getLogger(__name__)


class NoApiKey(Exception):
    """Raised when no AI chat/STT API key is configured for the requested capability."""


def _chat_providers():
    """Return ordered list of (name, api_key, base_url, default_model) for configured chat providers."""
    providers = []
    if os.environ.get("OPENAI_API_KEY"):
        providers.append((
            "openai",
            os.environ["OPENAI_API_KEY"],
            None,
            os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
        ))
    if os.environ.get("GROQ_API_KEY"):
        providers.append((
            "groq",
            os.environ["GROQ_API_KEY"],
            "https://api.groq.com/openai/v1",
            os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b"),
        ))
        providers.append((
            "groq_qwen",
            os.environ["GROQ_API_KEY"],
            "https://api.groq.com/openai/v1",
            "qwen/qwen3.8-27b",
        ))
        providers.append((
            "groq_20b",
            os.environ["GROQ_API_KEY"],
            "https://api.groq.com/openai/v1",
            "openai/gpt-oss-20b",
        ))
    gemini_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if gemini_key:
        providers.append((
            "gemini",
            gemini_key,
            "https://generativelanguage.googleapis.com/v1beta/openai/",
            os.environ.get("GEMINI_MODEL", "gemini-2.5-flash"),
        ))
    if os.environ.get("MISTRAL_API_KEY"):
        providers.append((
            "mistral",
            os.environ["MISTRAL_API_KEY"],
            "https://api.mistral.ai/v1",
            os.environ.get("MISTRAL_MODEL", "mistral-small-latest"),
        ))
    if os.environ.get("OPENROUTER_API_KEY"):
        providers.append((
            "openrouter",
            os.environ["OPENROUTER_API_KEY"],
            "https://openrouter.ai/api/v1",
            os.environ.get("OPENROUTER_MODEL", "meta-llama/llama-3.3-70b-instruct:free"),
        ))
        providers.append((
            "openrouter_gemma",
            os.environ["OPENROUTER_API_KEY"],
            "https://openrouter.ai/api/v1",
            "google/gemma-3-27b-it:free",
        ))
    if os.environ.get("HF_TOKEN"):
        providers.append((
            "huggingface",
            os.environ["HF_TOKEN"],
            "https://router.huggingface.co/v1",
            os.environ.get("HF_MODEL", "Qwen/Qwen2.5-72B-Instruct"),
        ))
    return providers


def _pollinations_chat(system: str, user: str, json_mode: bool, timeout: float) -> str:
    """Zero-key free fallback via Pollinations OpenAI-compatible endpoint."""
    import json
    import urllib.request
    sys_msg = system + ("\nReturn ONLY a valid JSON object, no markdown." if json_mode else "")
    payload = {
        "model": "openai",
        "messages": [{"role": "system", "content": sys_msg}, {"role": "user", "content": user}],
    }
    req = urllib.request.Request(
        "https://text.pollinations.ai/openai",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "LeviCEFR/1.0"},
    )
    with urllib.request.urlopen(req, timeout=min(timeout, 30.0)) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    content = (data.get("choices", [{}])[0].get("message", {}).get("content") or "").strip()
    if json_mode and content.startswith("```"):
        lines = content.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        content = "\n".join(lines).strip()
    if not content:
        raise ValueError("Empty response from Pollinations")
    return content


def has_any_chat_key() -> bool:
    return bool(_chat_providers())


def chat_completion(
    system: str,
    user: str,
    *,
    json_mode: bool = False,
    max_tokens: int = 1200,
    temperature: float = 0.25,
    timeout: float = 45.0,
    openai_model_env: str | None = None,
) -> str:
    """Call the first working LLM provider; automatically fall back on 429/quota/server errors."""
    providers = _chat_providers()
    allow_zero_key = os.environ.get("ENABLE_POLLINATIONS_FALLBACK") == "1"
    if not providers and not allow_zero_key:
        raise NoApiKey("Hech qanday AI kaliti topilmadi (OPENAI_API_KEY, GROQ_API_KEY yoki GEMINI_API_KEY).")

    from openai import OpenAI

    last_err = None
    for name, api_key, base_url, model in providers:
        if name == "openai" and openai_model_env and os.environ.get(openai_model_env):
            model = os.environ[openai_model_env]
        try:
            kwargs = {"api_key": api_key, "timeout": timeout, "max_retries": 1}
            if base_url:
                kwargs["base_url"] = base_url
            client = OpenAI(**kwargs)

            eff_max = max_tokens
            if any(tag in model.lower() for tag in ("gpt-oss", "qwen3")) and eff_max < 1500:
                eff_max = 1500

            req = {
                "model": model,
                "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
                "max_tokens": eff_max,
                "temperature": temperature,
            }
            if json_mode:
                req["response_format"] = {"type": "json_object"}

            try:
                resp = client.chat.completions.create(**req)
            except Exception as inner_err:
                # Some fallback models/endpoints reject response_format; retry without it
                if json_mode and ("response_format" in str(inner_err).lower() or "400" in str(inner_err)):
                    req.pop("response_format", None)
                    resp = client.chat.completions.create(**req)
                else:
                    raise

            content = (resp.choices[0].message.content or "").strip()
            if not content:
                raise ValueError(f"Empty response from provider '{name}' ({model})")
            if json_mode and content.startswith("```"):
                # Strip markdown ```json ... ``` fences if a fallback model wrapped it
                lines = content.splitlines()
                if lines and lines[0].startswith("```"):
                    lines = lines[1:]
                if lines and lines[-1].strip() == "```":
                    lines = lines[:-1]
                content = "\n".join(lines).strip()
            return content
        except Exception as exc:
            last_err = exc
            log.warning("AI provider '%s' failed (%s), trying next fallback if available...", name, exc)
            continue

    if allow_zero_key or os.environ.get("ENABLE_POLLINATIONS_FALLBACK") == "1":
        try:
            return _pollinations_chat(system, user, json_mode, timeout)
        except Exception as exc:
            last_err = exc
            log.warning("Zero-key Pollinations fallback failed: %s", exc)

    if last_err:
        raise last_err
    raise NoApiKey("Hech qanday AI kaliti topilmadi.")


def transcribe_audio(data: bytes, filename: str, timeout: float = 60.0) -> str:
    """Speech-to-text using OpenAI Whisper first, then free Groq Whisper fallback."""
    providers = []
    if os.environ.get("OPENAI_API_KEY"):
        providers.append((
            "openai",
            os.environ["OPENAI_API_KEY"],
            None,
            os.environ.get("OPENAI_TRANSCRIBE_MODEL", "whisper-1"),
        ))
    if os.environ.get("GROQ_API_KEY"):
        providers.append((
            "groq",
            os.environ["GROQ_API_KEY"],
            "https://api.groq.com/openai/v1",
            os.environ.get("GROQ_TRANSCRIBE_MODEL", "whisper-large-v3-turbo"),
        ))
    if not providers:
        raise NoApiKey("Ovozni matnga oʻgirish uchun OPENAI_API_KEY yoki GROQ_API_KEY kerak.")

    from openai import OpenAI

    last_err = None
    for name, api_key, base_url, model in providers:
        try:
            kwargs = {"api_key": api_key, "timeout": timeout, "max_retries": 1}
            if base_url:
                kwargs["base_url"] = base_url
            client = OpenAI(**kwargs)
            resp = client.audio.transcriptions.create(
                model=model,
                file=(filename, data),
                language="en",
            )
            return (getattr(resp, "text", "") or "").strip()
        except Exception as exc:
            last_err = exc
            log.warning("STT provider '%s' failed (%s), trying next fallback...", name, exc)
            continue

    raise last_err


# Map OpenAI voice names -> natural British/Neutral Edge-TTS voices (100% free, no API key)
EDGE_VOICE_MAP = {
    "onyx": "en-GB-RyanNeural",
    "echo": "en-US-GuyNeural",
    "nova": "en-GB-SoniaNeural",
    "shimmer": "en-GB-LibbyNeural",
    "alloy": "en-AU-NatashaNeural",
    "fable": "en-GB-ThomasNeural",
}


def edge_tts_bytes(voice: str, text: str) -> bytes:
    """Synthesize MP3 bytes using free Microsoft Edge-TTS (zero API key required)."""
    import edge_tts

    edge_voice = EDGE_VOICE_MAP.get((voice or "").lower(), "en-GB-RyanNeural")

    async def _run(out_file: str):
        comm = edge_tts.Communicate(text, edge_voice)
        await comm.save(out_file)

    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tmp:
        tmp_path = tmp.name
    try:
        try:
            asyncio.run(_run(tmp_path))
        except RuntimeError:
            # In case an event loop is already running in this thread
            loop = asyncio.new_event_loop()
            try:
                loop.run_until_complete(_run(tmp_path))
            finally:
                loop.close()
        return Path(tmp_path).read_bytes()
    finally:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass


def synthesize_tts(voice: str, text: str) -> bytes:
    """Synthesize MP3 speech: try OpenAI TTS if configured, automatically fall back to free Edge-TTS."""
    key = os.environ.get("OPENAI_API_KEY")
    if key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=key, timeout=90.0, max_retries=1)
            resp = client.audio.speech.create(
                model=os.environ.get("OPENAI_TTS_MODEL", "tts-1"),
                voice=voice,
                input=text,
                response_format="mp3",
            )
            return resp.content
        except Exception as exc:
            log.warning("OpenAI TTS failed (%s), falling back to free Edge-TTS", exc)
    return edge_tts_bytes(voice, text)
