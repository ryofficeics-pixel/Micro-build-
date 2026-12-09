"""Replaceable TTS adapter layer. Each provider turns text -> mono WAV file and returns duration (s).
Providers never fall back silently: failure raises TTSError with an actionable message."""
from __future__ import annotations
import json, os, struct, urllib.request, urllib.error, wave, hashlib
from abc import ABC, abstractmethod
from pathlib import Path
from pipeline.common.config import ROOT, load_toml


class TTSError(RuntimeError):
    pass


def wav_duration(p: Path) -> float:
    with wave.open(str(p), "rb") as w:
        return w.getnframes() / w.getframerate()


class TTSProvider(ABC):
    name = "base"

    @abstractmethod
    def fingerprint(self, length_scale: float) -> str:
        """String identifying everything that changes the audio (cache key)."""

    @abstractmethod
    def synth(self, text: str, out: Path, length_scale: float = 1.0) -> float:
        """Write mono 16-bit WAV to `out`; return duration in seconds."""


class PiperProvider(TTSProvider):
    name = "piper"

    def __init__(self, cfg: dict):
        self.cfg = cfg
        self.model = ROOT / cfg["model_dir"] / f"{cfg['voice']}.onnx"
        self._voice = None

    def fingerprint(self, length_scale):
        return f"piper|{self.cfg['voice']}|{length_scale:.4f}|{self.cfg['noise_scale']}|{self.cfg['noise_w_scale']}"

    def _load(self):
        if self._voice is None:
            if not self.model.exists():
                raise TTSError(f"Piper voice model missing: {self.model}. Run: scripts/mb fetch-voice")
            try:
                from piper import PiperVoice
            except ImportError as e:
                raise TTSError("piper-tts not installed: pip install -r requirements.txt") from e
            self._voice = PiperVoice.load(str(self.model))
        return self._voice

    def synth(self, text, out, length_scale=1.0):
        from piper import SynthesisConfig
        v = self._load()
        cfg = SynthesisConfig(length_scale=length_scale, noise_scale=self.cfg["noise_scale"],
                              noise_w_scale=self.cfg["noise_w_scale"], normalize_audio=True)
        out.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(out), "wb") as w:
            v.synthesize_wav(text, w, syn_config=cfg)
        return wav_duration(out)


class _HTTPProvider(TTSProvider):
    """Shared helpers for cloud providers. Credentials only from environment variables."""

    def _env(self, key_name: str) -> str:
        var = self.cfg[key_name]
        val = os.environ.get(var)
        if not val:
            raise TTSError(f"{self.name}: environment variable {var} is not set (credentials are never stored in the repo)")
        return val

    def _post(self, url, headers, data: bytes) -> bytes:
        req = urllib.request.Request(url, data=data, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            raise TTSError(f"{self.name}: HTTP {e.code} from {url.split('?')[0]} (check key/voice/quota)") from e
        except urllib.error.URLError as e:
            raise TTSError(f"{self.name}: network error: {e.reason}") from e

    @staticmethod
    def _pcm_to_wav(pcm: bytes, rate: int, out: Path):
        out.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(out), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)


class ElevenLabsProvider(_HTTPProvider):
    """STATUS: interface implemented, unit-tested with a mocked transport; NOT validated against the live API."""
    name = "elevenlabs"

    def __init__(self, cfg):
        self.cfg = cfg

    def fingerprint(self, length_scale):
        vid = os.environ.get(self.cfg["voice_id_env"], "?")
        return f"elevenlabs|{vid}|{self.cfg['model']}|{self.cfg['stability']}|{length_scale:.3f}"

    def synth(self, text, out, length_scale=1.0):
        key, vid = self._env("api_key_env"), self._env("voice_id_env")
        body = json.dumps({"text": text, "model_id": self.cfg["model"],
                           "voice_settings": {"stability": self.cfg["stability"], "similarity_boost": self.cfg["similarity_boost"],
                                              "speed": max(0.7, min(1.2, 1.0 / length_scale))}}).encode()
        pcm = self._post(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=pcm_24000",
                         {"xi-api-key": key, "Content-Type": "application/json"}, body)
        self._pcm_to_wav(pcm, 24000, out)
        return wav_duration(out)


class AzureProvider(_HTTPProvider):
    """STATUS: interface implemented, unit-tested with a mocked transport; NOT validated against the live API."""
    name = "azure"

    def __init__(self, cfg):
        self.cfg = cfg

    def fingerprint(self, length_scale):
        return f"azure|{self.cfg['voice']}|{length_scale:.3f}"

    def synth(self, text, out, length_scale=1.0):
        key, region = self._env("api_key_env"), self._env("region_env")
        from xml.sax.saxutils import escape
        rate = f"{(1.0 / length_scale - 1.0) * 100:+.0f}%"
        ssml = (f"<speak version='1.0' xml:lang='en-US'><voice name='{self.cfg['voice']}'>"
                f"<prosody rate='{rate}'>{escape(text)}</prosody></voice></speak>").encode()
        pcm = self._post(f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1",
                         {"Ocp-Apim-Subscription-Key": key, "Content-Type": "application/ssml+xml",
                          "X-Microsoft-OutputFormat": "raw-24khz-16bit-mono-pcm", "User-Agent": "tts-client"}, ssml)
        self._pcm_to_wav(pcm, 24000, out)
        return wav_duration(out)


PROVIDERS = {"piper": PiperProvider, "elevenlabs": ElevenLabsProvider, "azure": AzureProvider}


def load_profile() -> dict:
    return load_toml(ROOT / "config" / "voice_profile.toml")


def get_provider(name: str | None = None) -> TTSProvider:
    prof = load_profile()
    name = name or prof["provider"]["active"]
    if name not in PROVIDERS:
        raise TTSError(f"unknown TTS provider '{name}'. Available: {list(PROVIDERS)}")
    return PROVIDERS[name](prof["provider"][name])
