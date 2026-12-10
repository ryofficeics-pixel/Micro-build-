"""Regression tests for the Qwen3-TTS narrator integration (no model is loaded: the worker is mocked)."""
import json, wave
from pathlib import Path
import numpy as np
import pytest
from pipeline.voice import narrate, tts
from pipeline.voice.tts import load_profile, TTSError


class FixedRate(tts.TTSProvider):
    """No rate control (like qwen3): fixed 3.0 s of tone per line."""
    name = "fixed"
    supports_rate = False

    def __init__(self, dur=3.0): self.dur = dur; self.calls = 0

    def fingerprint(self, ls): return "fixed"

    def synth(self, text, out, length_scale=1.0):
        self.calls += 1
        sr = 24000
        t = np.arange(int(self.dur * sr)) / sr
        x = (0.3 * np.sin(2 * np.pi * 220 * t) * 32767).astype("<i2")
        with wave.open(str(out), "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(x.tobytes())
        return self.dur


def test_profile_valid_and_rollback_available():
    p = load_profile()
    assert p["provider"]["active"] in tts.PROVIDERS
    assert "piper" in p["provider"] and "piper" in tts.PROVIDERS      # rollback path kept
    q = p["provider"]["qwen3"]
    assert q["supports_speed_control"] is False and q["seed"] == 1234
    assert (tts.ROOT / q["reference_audio"]).exists() and (tts.ROOT / q["reference_text"]).exists()
    assert json.loads((tts.ROOT / q["design_file"]).read_text())["narrator"]


def test_qwen_provider_registered_without_rate():
    assert tts.PROVIDERS["qwen3"].supports_rate is False
    assert tts.PROVIDERS["piper"].supports_rate is True


def test_pronunciation_dictionary():
    assert narrate.pronounce("Hello MICRO BUILD fans", {"MICRO BUILD": "Micro Build"}) == "Hello Micro Build fans"
    assert narrate.pronounce("trussy truss", {"truss": "truss-x"}) == "trussy truss-x"   # whole words only


def test_fit_line_no_speedup_when_no_rate_control(tmp_path):
    d, s = narrate.fit_line(FixedRate(3.0), "hi", tmp_path / "a.wav", window=3.5, base_scale=1.0)
    assert s == 1.0 and abs(d - 3.0) < 0.1


def test_fit_line_overflow_raises_not_speeds_up(tmp_path):
    p = FixedRate(3.0)
    with pytest.raises(TTSError, match="not sped up"):
        narrate.fit_line(p, "hi", tmp_path / "a.wav", window=2.0, base_scale=1.0)
    assert p.calls == 1


def test_finish_line_no_clipping_and_fades():
    x = (np.sin(np.linspace(0, 400, 24000)) * 0.99).astype(np.float32)
    y = narrate.finish_line(x)
    assert np.max(np.abs(y)) <= 0.95 + 1e-6
    assert y[0] == 0.0 and abs(y[-1]) < 0.01


def test_seed_is_deterministic_per_text():
    assert tts.QwenProvider._seed("a line", 1234, 0) == tts.QwenProvider._seed("a line", 1234, 0)
    assert tts.QwenProvider._seed("a line", 1234, 0) != tts.QwenProvider._seed("a line", 1234, 1)
    assert tts.QwenProvider._seed("a line", 1234, 0) != tts.QwenProvider._seed("other", 1234, 0)


def test_trim_speech_skips_low_pre_speech_noise():
    sr = narrate.SR
    noise = 0.005 * np.ones(int(0.4 * sr), dtype=np.float32)
    speech = (0.3 * np.sin(np.linspace(0, 2000, sr))).astype(np.float32)
    y = narrate.trim_speech(np.concatenate([np.zeros(int(0.1 * sr), np.float32), noise, speech]))
    assert len(y) / sr < 1.1          # the 0.4 s hum is dropped (only a short pad remains)


def test_hook_too_long_is_rejected(tmp_path):
    import pytest
    from pipeline.voice import narrate
    from pipeline.voice.tts import TTSError

    class Fake:
        name = "fake"; supports_rate = False
        def fingerprint(self, s): return "fp"
        def synth(self, text, out, scale):
            narrate.write_wav(out, (0.3 * np.sin(np.linspace(0, 3000, int(narrate.SR * 3.0)))).astype(np.float32))
    with pytest.raises(TTSError):
        narrate.build_hook({"hook": "Why is this hook far too long?"}, Fake(), tmp_path, 1.0, {})


def test_hook_ok_and_none(tmp_path):
    from pipeline.voice import narrate

    class Fake:
        name = "fake"; supports_rate = False
        def fingerprint(self, s): return "fp"
        def synth(self, text, out, scale):
            narrate.write_wav(out, (0.3 * np.sin(np.linspace(0, 1500, int(narrate.SR * 1.8)))).astype(np.float32))
    h = narrate.build_hook({"hook": "Why do arches hold?"}, Fake(), tmp_path, 1.0, {})
    assert h["at"] == 0.15 and 1.7 < h["dur"] < 1.9 and h["end"] <= 2.75 and (tmp_path / "hook.wav").exists()
    assert narrate.build_hook({}, Fake(), tmp_path, 1.0, {}) is None
