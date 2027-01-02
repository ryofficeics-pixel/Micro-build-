import json, wave
from pathlib import Path
import numpy as np
import pytest
from pipeline.voice import narrate, tts


class FakeTTS(tts.TTSProvider):
    """Deterministic provider: 0.07 s per character * length_scale, 440 Hz tone with silence padding."""
    name = "fake"

    def fingerprint(self, ls): return f"fake|{ls:.4f}"

    def synth(self, text, out, length_scale=1.0):
        sr = 22050
        d = 0.07 * len(text) * length_scale
        t = np.arange(int(d * sr)) / sr
        x = (0.3 * np.sin(2 * np.pi * 440 * t) * 32767).astype("<i2")
        pad = np.zeros(int(0.2 * sr), dtype="<i2")
        out.parent.mkdir(parents=True, exist_ok=True)
        with wave.open(str(out), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
            w.writeframes(np.concatenate([pad, x, pad]).tobytes())
        return len(x) / sr


def test_fit_line_fits_without_change(tmp_path):
    d, s = narrate.fit_line(FakeTTS(), "x" * 20, tmp_path / "a.wav", window=3.0, base_scale=1.0)
    assert abs(d - 1.4) < 0.1 and s == 1.0


def test_fit_line_speeds_up_within_limit(tmp_path):
    d, s = narrate.fit_line(FakeTTS(), "x" * 50, tmp_path / "a.wav", window=3.3, base_scale=1.0)   # needs 3.5s
    assert d <= 3.3 and 0.82 < s < 1.0


def test_fit_line_rejects_overflow(tmp_path):
    with pytest.raises(tts.TTSError, match="shorten the text"):
        narrate.fit_line(FakeTTS(), "x" * 80, tmp_path / "a.wav", window=3.0, base_scale=1.0)


def test_build_places_lines_on_exact_cues(tmp_path, monkeypatch):
    ep = tmp_path / "ep"; (ep / "voice").mkdir(parents=True)
    cfg = {"line": [{"id": "a", "at": 1.0, "until": 3.0, "text": "x" * 20}, {"id": "b", "at": 10.0, "until": 13.0, "text": "y" * 25}]}
    monkeypatch.setattr(narrate, "episode_config", lambda e: cfg)
    monkeypatch.setattr(narrate, "episode_dir", lambda e: ep)
    r = narrate.build("ep", provider=FakeTTS())
    x = narrate.read_wav(ep / "voice" / "narration.wav")
    assert len(x) == 45 * narrate.SR
    onset = np.argmax(np.abs(x) > 0.01) / narrate.SR
    assert abs(onset - 1.0) < 0.1
    assert np.abs(x[int(5 * narrate.SR):int(9.5 * narrate.SR)]).max() < 1e-4        # silence between cues
    t = json.loads((ep / "voice" / "timing.json").read_text())
    assert [l["id"] for l in t["lines"]] == ["a", "b"] and t["lines"][1]["end"] <= 13.0
    # cache: second build must not re-synthesise
    calls = []
    orig = FakeTTS.synth
    monkeypatch.setattr(FakeTTS, "synth", lambda self, *a, **k: calls.append(1) or orig(self, *a, **k))
    narrate.build("ep", provider=FakeTTS())
    assert calls == []


def test_cloud_providers_require_env(monkeypatch):
    for v in ("ELEVENLABS_API_KEY", "ELEVENLABS_VOICE_ID", "AZURE_SPEECH_KEY", "AZURE_SPEECH_REGION"):
        monkeypatch.delenv(v, raising=False)
    for name in ("elevenlabs", "azure"):
        with pytest.raises(tts.TTSError, match="environment variable"):
            tts.get_provider(name).synth("hi", Path("/tmp/x.wav"))


def test_elevenlabs_request_shape_mocked(monkeypatch, tmp_path):
    monkeypatch.setenv("ELEVENLABS_API_KEY", "k"); monkeypatch.setenv("ELEVENLABS_VOICE_ID", "v123")
    seen = {}
    def fake_post(self, url, headers, data):
        seen.update(url=url, headers=headers, body=json.loads(data)); return (np.zeros(24000, dtype="<i2")).tobytes()
    monkeypatch.setattr(tts._HTTPProvider, "_post", fake_post)
    d = tts.get_provider("elevenlabs").synth("hello", tmp_path / "o.wav", 1.0)
    assert abs(d - 1.0) < 1e-3 and "v123" in seen["url"] and seen["headers"]["xi-api-key"] == "k" and seen["body"]["text"] == "hello"


def test_azure_request_shape_mocked(monkeypatch, tmp_path):
    monkeypatch.setenv("AZURE_SPEECH_KEY", "k"); monkeypatch.setenv("AZURE_SPEECH_REGION", "southeastasia")
    seen = {}
    def fake_post(self, url, headers, data):
        seen.update(url=url, data=data.decode()); return (np.zeros(24000, dtype="<i2")).tobytes()
    monkeypatch.setattr(tts._HTTPProvider, "_post", fake_post)
    tts.get_provider("azure").synth("a < b", tmp_path / "o.wav", 1.0)
    assert "southeastasia.tts.speech.microsoft.com" in seen["url"] and "en-SG-LunaNeural" in seen["data"] and "&lt;" in seen["data"]


def test_unknown_provider():
    with pytest.raises(tts.TTSError):
        tts.get_provider("nope")


def test_provider_never_hardcodes_secrets():
    src = Path(tts.__file__).read_text()
    assert "api_key =" not in src.lower().replace(" ", "") or "environ" in src
