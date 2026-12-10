"""Procedural sound design (numpy only): SFX + music bed. Deterministic (seeded), license-free by construction.
Stems are written separately so QC/mixing can verify narration intelligibility."""
from __future__ import annotations
import math
import numpy as np
from pipeline.common.config import pipeline_config, episode_config, episode_dir, totals
from pipeline.voice.narrate import write_wav, SR


def _t(d):
    return np.arange(int(d * SR)) / SR


def _env(n, a=0.005, r=0.05):
    e = np.ones(n, dtype=np.float32)
    na, nr = max(1, min(int(a * SR), n // 2)), max(1, min(int(r * SR), n // 2))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


def _lp(x, f):
    """One-pole low-pass."""
    a = math.exp(-2 * math.pi * f / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):          # short buffers only
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y


def _noise(n, rng):
    return rng.standard_normal(n).astype(np.float32)


def sfx(kind: str, dur: float, rng) -> np.ndarray:
    t = _t(dur)
    n = len(t)
    if kind == "engine":
        f0 = 38 + 4 * np.sin(2 * np.pi * 0.7 * t)
        ph = 2 * np.pi * np.cumsum(f0) / SR
        x = sum(np.sin(k * ph) / k for k in range(1, 7)) * 0.35 + _lp(_noise(n, rng), 300) * 0.5
        x *= (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t))
        return (x * _env(n, 0.4, 0.5) * 0.5).astype(np.float32)
    if kind == "creak":
        f = 520 + 380 * np.sin(2 * np.pi * 1.3 * t) + 220 * np.sin(2 * np.pi * 5.1 * t)
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = np.sign(np.sin(ph)) * 0.25 + np.sin(ph * 1.5) * 0.15
        x *= (0.5 + 0.5 * np.sin(2 * np.pi * 7 * t) ** 2)
        return (_lp(x.astype(np.float32), 2200) * _env(n, 0.15, 0.4) * 0.45).astype(np.float32)
    if kind == "fold":
        x = _noise(n, rng) * np.exp(-t * 28) * 0.6 + np.sin(2 * np.pi * 180 * t) * np.exp(-t * 18) * 0.5
        return x.astype(np.float32)
    if kind == "tap":
        return (np.sin(2 * np.pi * 420 * t) * np.exp(-t * 55) * 0.7 + _noise(n, rng) * np.exp(-t * 120) * 0.2).astype(np.float32)
    if kind in ("ding", "chime"):
        notes = [784, 988, 1175, 1568] if kind == "chime" else [1175]
        x = np.zeros(n, dtype=np.float32)
        for i, f in enumerate(notes):
            s = int(i * 0.11 * SR)
            tt = t[: n - s]
            x[s:] += (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2.76 * f * tt)) * np.exp(-tt * (4 if kind == "chime" else 6)) * 0.35
        return x
    if kind == "thud":
        f = 70 * np.exp(-t * 8) + 38
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * 0.9 + _lp(_noise(n, rng), 600) * np.exp(-t * 25) * 0.4
        return x.astype(np.float32)
    if kind == "clank":
        x = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((830, 14), (1290, 18), (2130, 24), (3370, 30))) * 0.25
        return x.astype(np.float32)
    if kind == "crane":
        base = np.sin(2 * np.pi * (90 + 6 * np.sin(2 * np.pi * 0.4 * t)) * t) * 0.18 + _lp(_noise(n, rng), 500) * 0.22
        base *= 0.8 + 0.2 * np.sin(2 * np.pi * 3 * t)
        return (base * _env(n, 0.8, 1.0) * 0.55).astype(np.float32)
    raise ValueError(f"unknown sfx kind '{kind}'")


def build_sfx(cfg: dict) -> np.ndarray:
    rng = np.random.default_rng(7)
    total = np.zeros(int(pipeline_config()["output"]["duration_s"] * SR), dtype=np.float32)
    for c in cfg.get("sfx", []):
        x = sfx(c["kind"], c["dur"], rng)
        a = int(c["at"] * SR)
        total[a:a + len(x)] += x[: len(total) - a]
    return total


def _pluck(f, dur, amp=1.0):
    t = _t(dur)
    x = (np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 9) + 0.15 * np.sin(2 * np.pi * 4.01 * f * t) * np.exp(-t * 20))
    return (x * np.exp(-t * 4.5) * _env(len(t), 0.004, 0.05) * amp).astype(np.float32)


def build_music(cfg: dict, total_s: float | None = None) -> np.ndarray:
    """Playful light marimba/pad loop in C major: C - Am - F - G, 4 beats per chord, gentle arpeggio + bass."""
    m = cfg.get("music", {})
    bpm = m.get("bpm", 104)
    total_s = total_s if total_s is not None else pipeline_config()["output"]["duration_s"]
    n = int(total_s * SR)
    out = np.zeros(n, dtype=np.float32)
    beat = 60.0 / bpm
    midi = lambda k: 440.0 * 2 ** ((k - 69) / 12)
    chords = [(60, 64, 67), (57, 60, 64), (53, 57, 60), (55, 59, 62)]
    t = 0.0
    bar = 0
    while t < total_s:
        ch = chords[bar % 4]
        for i in range(8):                       # eighth-note arpeggio
            tt = t + i * beat / 2
            if tt >= total_s:
                break
            note = ch[[0, 1, 2, 1, 2, 1, 0, 1][i]] + (12 if i % 4 == 2 else 0)
            x = _pluck(midi(note + 12), 0.5, 0.5 if i % 2 == 0 else 0.35)
            a = int(tt * SR)
            out[a:a + len(x)] += x[: n - a]
        a = int(t * SR)
        bass = _pluck(midi(ch[0] - 12), 1.0, 0.6)
        out[a:a + len(bass)] += bass[: n - a]
        pad = sum(np.sin(2 * np.pi * midi(k) * _t(4 * beat)) for k in ch) * 0.06 * _env(int(4 * beat * SR), 0.25, 0.6)
        out[a:a + len(pad)] += pad[: n - a].astype(np.float32)
        t += 4 * beat
        bar += 1
    # intro fade-in and a natural ending: last 2.0 s fade out
    fi, fo = int(0.5 * SR), int(2.0 * SR)
    out[:fi] *= np.linspace(0, 1, fi)
    out[-fo:] *= np.linspace(1, 0, fo)
    return out * 0.5


def build(ep: str):
    cfg = episode_config(ep)
    d = episode_dir(ep) / "voice"
    d.mkdir(exist_ok=True)
    write_wav(d / "sfx.wav", np.clip(build_sfx(cfg), -1, 1) * 0.8)
    write_wav(d / "music.wav", np.clip(build_music(cfg, totals()["total_s"]), -1, 1))   # covers hook + body
