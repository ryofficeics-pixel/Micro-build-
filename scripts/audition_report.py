"""Objective metrics for audition samples -> audition/REPORT.md (operator still scores by ear).
usage: .venv/bin/python scripts/audition_report.py"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from pipeline.qc.qc import voice_fingerprint

TEXT_WORDS = 53   # words in the audition narration


def lufs(p):
    r = subprocess.run(["ffmpeg", "-v", "info", "-nostats", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r); pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)
    return (float(i[-1]) if i else None, float(pk[-1]) if pk else None)


def pauses(x, sr, thr=0.01, min_s=0.25):
    win = int(sr * 0.02); env = np.array([np.sqrt(np.mean(x[i:i + win] ** 2)) for i in range(0, len(x) - win, win)])
    sil = env < thr; runs, cur = [], 0
    for s in sil:
        cur = cur + 1 if s else 0
        if not s and cur == 0:
            pass
        if not s:
            if cur: runs.append(cur)
    # runs of consecutive silent windows
    runs, cur = [], 0
    for s in sil:
        if s: cur += 1
        else:
            if cur: runs.append(cur * 0.02)
            cur = 0
    runs = [r for r in runs if r >= min_s]
    return len(runs), (max(runs) if runs else 0.0)


def f0_stats(x, sr):
    n = 2048; f = []
    for i in range(0, len(x) - n, n // 2):
        fr = x[i:i + n]
        if np.sqrt(np.mean(fr ** 2)) < 0.02: continue
        ac = np.correlate(fr, fr, "full")[n - 1:]
        lo, hi = int(sr / 400), int(sr / 70); k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] / (ac[0] + 1e-9) > 0.4: f.append(sr / k)
    f = np.array(f)
    if len(f) < 5: return 0, 0
    st = 12 * np.log2(f / np.median(f))
    return float(np.median(f)), float(np.percentile(st, 90) - np.percentile(st, 10))


def main():
    A = ROOT / "audition"
    meta = json.loads((A / "candidates.json").read_text()) if (A / "candidates.json").exists() else {}
    rows = []
    for p in sorted(A.glob("*.wav")):
        if p.name.startswith("_"): continue
        x, sr = sf.read(p); x = x if x.ndim == 1 else x.mean(1)
        d = len(x) / sr; I, pk = lufs(p); f0, rng = f0_stats(x, sr); npz, longest = pauses(x, sr)
        fp = voice_fingerprint(p)
        rows.append((p.stem, d, TEXT_WORDS / d, I, pk, f0, rng, npz, longest, fp["centroid_median"]))
    out = ["# Voice audition — objective metrics", "",
           "Same script for every sample (53 words). Metrics are computed automatically; **naturalness, warmth, cheerfulness and accent must be judged by ear** (rubric below).", "",
           "| sample | dur s | words/s | LUFS | peak dBFS | F0 median Hz | pitch range (st, p10-p90) | pauses ≥0.25s | longest pause s | centroid Hz |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r[0]} | {r[1]:.1f} | {r[2]:.2f} | {r[3]} | {r[4]} | {r[5]:.0f} | {r[6]:.1f} | {r[7]} | {r[8]:.2f} | {r[9]:.0f} |")
    out += ["", "## Candidate definitions", ""]
    for k, v in meta.items():
        out.append(f"- **{k}** {v['label']} — `{v['instruct']}`")
    out += ["", "## Operator rubric (score 1–5)", "", "| sample | natural | pronunciation | warmth | cheerful | clarity | emotion | comfort | series-fit | Asian-sounding? |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r[0]} |  |  |  |  |  |  |  |  |  |")
    (A / "REPORT.md").write_text("\n".join(out) + "\n")
    print("\n".join(out[:4 + len(rows) + 3]))


main()
