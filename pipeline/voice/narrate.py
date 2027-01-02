"""Narration timing: synth each line, fit it into its [at, until] window (adjusting speaking rate within
limits), then place it on a 45 s mono 48 kHz track exactly where the animation needs it."""
from __future__ import annotations
import hashlib, json, re, subprocess, wave
from pathlib import Path
import numpy as np
from pipeline.common.config import pipeline_config, episode_dir, episode_config, totals
from pipeline.voice.tts import TTSProvider, TTSError, get_provider, load_profile, wav_duration

SR = 48000
MIN_SCALE_FACTOR = 0.82        # never speed speech beyond ~22% (keeps delivery natural)


def clean(text: str) -> str:
    return re.sub(r"\*", "", text)


def pronounce(text: str, table: dict | None = None) -> str:
    """Apply the narrator pronunciation dictionary (whole words, case-insensitive) to the text sent to the TTS only."""
    table = load_profile().get("pronunciation", {}) if table is None else table
    for k, v in table.items():
        text = re.sub(rf"(?<!\w){re.escape(k)}(?!\w)", v, text, flags=re.I)
    return text


def finish_line(x: np.ndarray, target_rms=0.10, max_gain_db=6.0, fade_s=0.012) -> np.ndarray:
    """Per-line polish: gentle level match (so lines sit at one loudness), short fades (no clicks / abrupt cut-offs)."""
    rms = float(np.sqrt(np.mean(x ** 2))) + 1e-9
    g = float(np.clip(target_rms / rms, 10 ** (-max_gain_db / 20), 10 ** (max_gain_db / 20)))
    x = x * g
    peak = float(np.max(np.abs(x)) or 1.0)
    if peak > 0.95:
        x = x * (0.95 / peak)
    n = min(int(fade_s * SR), len(x) // 4)
    if n > 0:
        x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    return x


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


def trim_speech(x: np.ndarray, rel=0.06, win=0.02, pad=0.04, tail_thr=0.004) -> np.ndarray:
    """Onset = first 20 ms frame whose peak exceeds `rel` x the line's peak (skips low pre-speech breath/hum);
    end = last sample above tail_thr (keeps soft word endings). Used for providers without rate control (qwen3)."""
    n = int(win * SR)
    if len(x) < 2 * n:
        return trim_silence(x)
    pk = float(np.max(np.abs(x))) or 1.0
    fr = np.array([np.abs(x[i:i + n]).max() for i in range(0, len(x) - n, n)])
    on = np.where(fr > rel * pk)[0]
    if not len(on):
        return trim_silence(x)
    a = max(0, on[0] * n - int(pad * SR))
    idx = np.where(np.abs(x) > tail_thr)[0]
    b = min(len(x), idx[-1] + int(0.03 * SR)) if len(idx) else len(x)
    return x[a:b]


def fit_line(provider: TTSProvider, text: str, out: Path, window: float, base_scale: float):
    """Return (duration, length_scale). Speeds up (down to MIN_SCALE_FACTOR*base) only if the line overflows.
    Providers without rate control (supports_rate=False, e.g. qwen3) are NEVER sped up: the line must fit its window as spoken."""
    if not getattr(provider, "supports_rate", True):
        provider.synth(text, out, 1.0)
        dur = len(trim_speech(read_wav(out))) / SR
        if dur > window:
            raise TTSError(f"line needs {dur:.2f}s but its window is {window:.2f}s (narration is not sped up): shorten the text or "
                           f"widen [at, until] in episode.toml: '{text[:50]}…'")
        return dur, 1.0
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


HOOK_AT = 0.15          # s into the final export (hook voice starts almost immediately: first frame must already ask)


def build_hook(cfg: dict, provider: TTSProvider, vdir: Path, base_scale: float, pron: dict, force=False) -> dict | None:
    """Synthesize the 2-3 s hook question with the narrator voice. Lives on the FINAL timeline (0..hook_s); the body
    narration is delayed by hook_s in the mix. Returns {text, at, dur, end} or None when the episode has no hook."""
    t = totals()
    text_raw = cfg.get("hook")
    if not text_raw or t["hook_s"] <= 0:
        return None
    text = pronounce(clean(text_raw), pron)
    wav, meta = vdir / "hook_line.wav", vdir / "hook_line.json"
    key = hashlib.sha256((provider.fingerprint(base_scale) + text + "|hook-v1").encode()).hexdigest()[:12]
    if not force and wav.exists() and meta.exists() and json.loads(meta.read_text()).get("key") == key:
        pass
    else:
        provider.synth(text, wav, 1.0 if not getattr(provider, "supports_rate", True) else base_scale)
        meta.write_text(json.dumps({"key": key}))
    x = finish_line(trim_speech(read_wav(wav)))
    dur = len(x) / SR
    limit = t["hook_s"] - HOOK_AT - 0.25
    if dur > limit:
        raise TTSError(f"hook '{text_raw}' needs {dur:.2f}s but only {limit:.2f}s fit in the {t['hook_s']}s hook: shorten the question")
    write_wav(vdir / "hook.wav", x)
    return {"text": clean(text_raw), "raw": text_raw, "at": HOOK_AT, "dur": round(dur, 3), "end": round(HOOK_AT + dur, 3), "provider": provider.name}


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
    lines = cfg["line"]
    pron = load_profile().get("pronunciation", {})
    for i, ln in enumerate(lines):
        text = pronounce(clean(ln["text"]), pron)
        until = ln["until"]
        if not getattr(provider, "supports_rate", True):    # natural pace: may use the free gap before the next line / end card
            nxt = lines[i + 1]["at"] if i + 1 < len(lines) else out_cfg["duration_s"] - 0.3
            until = max(until, min(nxt - 0.3, out_cfg["duration_s"] - 0.3))
        key = hashlib.sha256((provider.fingerprint(base_scale) + text + f"{ln['at']}-{until}|v2").encode()).hexdigest()[:12]
        wav, meta = vdir / f"{ln['id']}.wav", vdir / f"{ln['id']}.json"
        if not force and wav.exists() and meta.exists() and json.loads(meta.read_text()).get("key") == key:
            m = json.loads(meta.read_text())
        else:
            dur, scale = fit_line(provider, text, wav, until - ln["at"], base_scale)
            m = {"key": key, "dur": dur, "length_scale": scale}
            meta.write_text(json.dumps(m))
        x = finish_line(trim_speech(read_wav(wav))) if not getattr(provider, "supports_rate", True) else trim_silence(read_wav(wav))
        a = int(ln["at"] * SR)
        total[a:a + len(x)] += x[: len(total) - a]
        timing.append({"id": ln["id"], "text": clean(ln["text"]), "raw": ln["text"], "at": ln["at"],
                       "dur": round(len(x) / SR, 3), "end": round(ln["at"] + len(x) / SR, 3), "until": round(until, 3),
                       "length_scale": round(m["length_scale"], 4), "provider": provider.name})
    peak = float(np.max(np.abs(total)) or 1.0)
    total = total * (0.9 / peak) if peak > 0.9 else total
    write_wav(vdir / "narration.wav", total)
    hook = build_hook(cfg, provider, vdir, base_scale, pron, force)
    (vdir / "timing.json").write_text(json.dumps({"provider": provider.name, "voice_profile": prof["profile"]["id"],
                                                  "profile_version": prof["profile"]["version"], "approved": prof["profile"]["approved"],
                                                  "hook": hook, "lines": timing}, indent=1))
    return {"lines": timing, "hook": hook}
