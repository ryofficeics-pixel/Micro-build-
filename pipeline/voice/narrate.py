"""Narration timing: synth each line, fit it into its [at, until] window (adjusting speaking rate within
limits), then place it on a 45 s mono 48 kHz track exactly where the animation needs it."""
from __future__ import annotations
import hashlib, json, re, subprocess, wave
from pathlib import Path
import numpy as np
from pipeline.common.config import pipeline_config, episode_dir, episode_config
from pipeline.voice.tts import TTSProvider, TTSError, get_provider, load_profile, wav_duration

SR = 48000
MIN_SCALE_FACTOR = 0.82        # never speed speech beyond ~22% (keeps delivery natural)


def clean(text: str) -> str:
    return re.sub(r"\*", "", text)


def read_wav(p: Path) -> np.ndarray:
    with wave.open(str(p), "rb") as w:
        assert w.getsampwidth() == 2 and w.getnchannels() == 1, f"{p}: expected mono 16-bit"
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        sr = w.getframerate()
    if sr != SR:   # linear resample (voice band-limited well below Nyquist)
        n = int(round(len(x) * SR / sr))
        x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x).astype(np.float32)
    return x


def write_wav(p: Path, x: np.ndarray, sr: int = SR):
    p.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(str(p), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())


def trim_silence(x: np.ndarray, thr=0.004, pad=0.03) -> np.ndarray:
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x
    a, b = max(0, idx[0] - int(pad * SR)), min(len(x), idx[-1] + int(pad * SR))
    return x[a:b]


def fit_line(provider: TTSProvider, text: str, out: Path, window: float, base_scale: float):
    """Return (duration, length_scale). Speeds up (down to MIN_SCALE_FACTOR*base) only if the line overflows."""
    scale = base_scale
    for _ in range(4):
        provider.synth(text, out, scale)
        x = trim_silence(read_wav(out))
        dur = len(x) / SR
        if dur <= window:
            return dur, scale
        new = scale * (window / dur) * 0.985
        if new < base_scale * MIN_SCALE_FACTOR:
            raise TTSError(f"line does not fit its {window:.2f}s window even at max allowed speed-up "
                           f"({dur:.2f}s needed at scale {scale:.2f}): shorten the text or widen [at, until]: '{text[:50]}…'")
        scale = new
    raise TTSError(f"could not converge on a rate for '{text[:40]}…'")


def build(ep: str, provider: TTSProvider | None = None, force=False) -> dict:
    cfg = episode_config(ep)
    out_cfg = pipeline_config()["output"]
    prof = load_profile()
    provider = provider or get_provider(cfg.get("tts_provider"))
    vdir = episode_dir(ep) / "voice"
    vdir.mkdir(exist_ok=True)
    base_scale = prof["provider"].get(provider.name, {}).get("length_scale", 1.0)
    total = np.zeros(int(out_cfg["duration_s"] * SR), dtype=np.float32)
    timing = []
    for ln in cfg["line"]:
        text = clean(ln["text"])
        key = hashlib.sha256((provider.fingerprint(base_scale) + text + f"{ln['at']}-{ln['until']}").encode()).hexdigest()[:12]
        wav, meta = vdir / f"{ln['id']}.wav", vdir / f"{ln['id']}.json"
        if not force and wav.exists() and meta.exists() and json.loads(meta.read_text()).get("key") == key:
            m = json.loads(meta.read_text())
        else:
            dur, scale = fit_line(provider, text, wav, ln["until"] - ln["at"], base_scale)
            m = {"key": key, "dur": dur, "length_scale": scale}
            meta.write_text(json.dumps(m))
        x = trim_silence(read_wav(wav))
        a = int(ln["at"] * SR)
        total[a:a + len(x)] += x[: len(total) - a]
        timing.append({"id": ln["id"], "text": clean(ln["text"]), "raw": ln["text"], "at": ln["at"],
                       "dur": round(len(x) / SR, 3), "end": round(ln["at"] + len(x) / SR, 3), "until": ln["until"],
                       "length_scale": round(m["length_scale"], 4), "provider": provider.name})
    peak = float(np.max(np.abs(total)) or 1.0)
    total = total * (0.9 / peak) if peak > 0.9 else total
    write_wav(vdir / "narration.wav", total)
    (vdir / "timing.json").write_text(json.dumps({"provider": provider.name, "voice_profile": prof["profile"]["id"],
                                                  "profile_version": prof["profile"]["version"], "approved": prof["profile"]["approved"],
                                                  "lines": timing}, indent=1))
    return {"lines": timing}
