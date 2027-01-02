"""Automated QC. Every check returns Result(name, passed, message, severity). Episode is 'complete' only if no FAIL.
Messages are actionable. Stdlib + numpy + ffmpeg/ffprobe."""
from __future__ import annotations
import colorsys, json, re, subprocess, tempfile, wave
from dataclasses import dataclass, asdict
from fractions import Fraction
from pathlib import Path
import numpy as np
from pipeline.common.config import pipeline_config, episode_dir, episode_config, character_spec, totals


@dataclass
class Result:
    name: str
    passed: bool
    message: str
    severity: str = "FAIL"          # FAIL blocks completion; WARN does not; INFO is informational
    value: object = None

    def level(self):
        return "PASS" if self.passed else self.severity


def _run(cmd):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True)


def probe(path: Path, count_frames=True) -> dict:
    cmd = ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams"]
    if count_frames:
        cmd += ["-count_frames"]
    r = _run(cmd + [path])
    if r.returncode != 0:
        raise RuntimeError(f"ffprobe failed on {path}: {r.stderr.strip()[:300]}")
    return json.loads(r.stdout)


# ------------------------------------------------------------------ VIDEO
def check_video(path: Path) -> list[Result]:
    o = pipeline_config()["output"]
    T = totals(o)      # final export = hook + body
    out = []
    try:
        info = probe(path)
    except RuntimeError as e:
        return [Result("video.readable", False, f"{e}. Re-run assembly: scripts/mb assemble")]
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    if not v:
        return [Result("video.stream", False, "no video stream in file")]
    nb = int(v.get("nb_read_frames", 0))
    out.append(Result("video.frames", nb == T["total_frames"], f"{nb} frames (required {T['total_frames']} = {T['body_frames']} body + {T['hook_frames']} hook)" + ("" if nb == T["total_frames"] else
                f". Check missing/extra frames in renders; the assembler pins -frames:v {T['total_frames']}."), value=nb))
    dur = float(info["format"]["duration"])
    out.append(Result("video.duration", abs(dur - T["total_s"]) <= 1 / o["fps"] / 2 + 1e-3,
                      f"{dur:.3f}s (required {T['total_s']}s ±{1/o['fps']/2:.3f})", value=dur))
    out.append(Result("video.resolution", (v["width"], v["height"]) == (o["width"], o["height"]),
                      f"{v['width']}x{v['height']} (required {o['width']}x{o['height']})"))
    fr = Fraction(v["r_frame_rate"])
    out.append(Result("video.fps", fr == o["fps"], f"{fr} fps (required {o['fps']})"))
    dar_ok = Fraction(v["width"], v["height"]) == Fraction(9, 16) and v.get("sample_aspect_ratio", "1:1") in ("1:1", "N/A")
    out.append(Result("video.aspect", dar_ok, f"{v['width']}:{v['height']} SAR {v.get('sample_aspect_ratio','1:1')} (required 9:16, square pixels)"))
    out.append(Result("video.codec", v["codec_name"] == o["video_codec"] and v["pix_fmt"] == o["pix_fmt"],
                      f"{v['codec_name']}/{v['pix_fmt']} (required {o['video_codec']}/{o['pix_fmt']})"))
    r = _run(["ffmpeg", "-v", "error", "-i", path, "-f", "null", "-"])
    out.append(Result("video.decode", r.returncode == 0 and not r.stderr.strip(), "decodes cleanly" if not r.stderr.strip()
                      else f"decode errors: {r.stderr.strip()[:200]}"))
    return out


def _detect(path: Path, vf: str):
    r = _run(["ffmpeg", "-v", "info", "-i", path, "-vf", vf, "-an", "-f", "null", "-"])
    return r.stderr


def check_black_and_freeze(path: Path) -> list[Result]:
    q = pipeline_config()["qc"]
    o = pipeline_config()["output"]
    out = []
    log = _detect(path, f"blackdetect=d=0.05:pix_th=0.10")
    bad = []
    for m in re.finditer(r"black_start:([\d.]+) black_end:([\d.]+)", log):
        a, b = float(m.group(1)), float(m.group(2))
        fade_zone = a >= totals(o)["total_s"] - 0.4            # intentional fade-to-black tail
        if b - a >= q["black_frame_max_s"] and not fade_zone:
            bad.append((a, b))
    out.append(Result("video.black_frames", not bad, "no black gaps" if not bad else
                      f"black gaps (not in fade-out) at {[(round(a,2), round(b,2)) for a,b in bad]}: a scene likely failed to render; re-render those frames",
                      value=bad))
    log = _detect(path, f"freezedetect=n=-60dB:d={q['freeze_max_s']}")
    fr = [(float(a), ) for a in re.findall(r"freeze_start: ([\d.]+)", log)]
    out.append(Result("video.freeze", not fr, "no frozen segments" if not fr else
                      f"frozen picture ≥{q['freeze_max_s']}s starting at {[f[0] for f in fr]}: add motion or shorten", "WARN"))
    return out


def sample_frames(path: Path, every_s=1.0) -> list[tuple[float, np.ndarray]]:
    W, H = 270, 480
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps=1/{every_s},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True)
    if r.returncode or not r.stdout:
        return []
    n = len(r.stdout) // (W * H * 3)
    a = np.frombuffer(r.stdout[: n * W * H * 3], dtype=np.uint8).reshape(n, H, W, 3)
    return [(i * every_s, a[i]) for i in range(n)]


def check_visual(path: Path, ep: str) -> list[Result]:
    out = []
    frames = sample_frames(path, 1.0)
    if not frames:
        return [Result("visual.sample", False, "could not sample frames")]
    blank = [round(t, 1) for t, im in frames if im.std() < 6 and t < totals()["total_s"] - 0.5]
    out.append(Result("visual.blank_frames", not blank, "no blank/flat frames" if not blank else
                      f"flat/blank frames at t={blank}s: check camera or scene contents"))
    # character presence heuristic: expected vest hue visible when the scene lists the character
    cfg = episode_config(ep)
    fps = pipeline_config()["output"]["fps"]
    H = totals()["hook_s"]
    for sc in cfg["scene"]:
        t0, t1 = sc["start_frame"] / fps + H, (sc["start_frame"] + sc["frames"]) / fps + H
        for nm in sc.get("characters", []):
            hexv = character_spec(nm)["colors"]["vest"].lstrip("#")
            r, g, b = [int(hexv[i:i + 2], 16) / 255 for i in (0, 2, 4)]
            h, s, v = colorsys.rgb_to_hsv(r, g, b)
            hits = 0
            sel = [im for t, im in frames if t0 <= t < t1]
            for im in sel:
                hsv = np.array([colorsys.rgb_to_hsv(*(p / 255)) for p in im.reshape(-1, 3)[::7]])
                dh = np.minimum(abs(hsv[:, 0] - h), 1 - abs(hsv[:, 0] - h))
                if ((dh < 0.04) & (hsv[:, 1] > 0.35) & (hsv[:, 2] > 0.25)).sum() >= 4:
                    hits += 1
            frac = hits / max(1, len(sel))
            out.append(Result(f"visual.character.{sc['id']}.{nm}", frac >= 0.3,
                              f"{nm} vest colour ({'#' + hexv}) visible in {hits}/{len(sel)} sampled frames",
                              "WARN", value=round(frac, 2)))
    return out


# ------------------------------------------------------------------ AUDIO
def _wav_from_video(path: Path):
    with tempfile.TemporaryDirectory() as td:
        _run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "48000", f"{td}/h.wav"])
        return _wav(Path(td) / "h.wav")


def _wav(p: Path):
    with wave.open(str(p), "rb") as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        return x.reshape(-1, w.getnchannels()).mean(axis=1), w.getframerate()


def _rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def check_audio(path: Path, ep: str) -> list[Result]:
    a = pipeline_config()["audio"]
    o = pipeline_config()["output"]
    out = []
    info = probe(path, count_frames=False)
    s = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not s:
        return [Result("audio.present", False, "no audio stream: run scripts/mb voice && scripts/mb assemble")]
    adur = float(s.get("duration", info["format"]["duration"]))
    out.append(Result("audio.present", True, f"{s['codec_name']} {s['sample_rate']} Hz {s['channels']}ch"))
    out.append(Result("audio.duration", abs(adur - totals(o)["total_s"]) < 0.06, f"audio {adur:.3f}s vs video {totals(o)['total_s']}s"))
    out.append(Result("audio.sample_rate", int(s["sample_rate"]) == pipeline_config()["output"]["audio_sample_rate"], f"{s['sample_rate']} Hz"))
    r = _run(["ffmpeg", "-v", "info", "-i", path, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"])
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    tp = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r.stderr)
    lufs = float(m[-1]) if m else None
    out.append(Result("audio.loudness", lufs is not None and abs(lufs - a["target_lufs"]) <= 1.5,
                      f"integrated {lufs} LUFS (target {a['target_lufs']} ±1.5); re-run mix", value=lufs))
    pk = float(tp[-1]) if tp else None
    out.append(Result("audio.true_peak", pk is not None and pk <= a["true_peak_db"] + 0.3,
                      f"true peak {pk} dBTP (limit {a['true_peak_db']}); clipping risk", value=pk))
    # clipping: count samples at full scale in decoded audio
    with tempfile.TemporaryDirectory() as td:
        _run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "48000", f"{td}/a.wav"])
        x, sr = _wav(Path(td) / "a.wav")
    clip = int((np.abs(x) > 0.999).sum())
    out.append(Result("audio.clipping", clip == 0, f"{clip} clipped samples"))
    tail = x[-int(0.12 * sr):]
    out.append(Result("audio.clean_ending", float(np.max(np.abs(tail))) < 0.05,
                      "audio fades out cleanly" if float(np.max(np.abs(tail))) < 0.05 else "abrupt audio ending: extend music/SFX fade-out"))
    # narration stems vs mix: presence, sync, ducking, dead air
    vd = episode_dir(ep) / "voice"
    tj = json.loads((vd / "timing.json").read_text())
    narr, nsr = _wav(vd / "narration.wav")
    music, _ = _wav(vd / "music.wav")
    H = totals()["hook_s"]        # music.wav covers hook + body; narration.wav/timing lines are body-timeline
    q = pipeline_config()["qc"]
    for ln in tj["lines"]:
        a0, a1 = int(ln["at"] * nsr), int(ln["end"] * nsr)
        seg = narr[a0:a1]
        active = np.where(np.abs(seg) > 0.01)[0]
        onset = ln["at"] + (active[0] / nsr if len(active) else 99)
        out.append(Result(f"audio.sync.{ln['id']}", len(active) > 0 and abs(onset - ln["at"]) <= q["sync_tolerance_s"],
                          f"speech onset {onset:.2f}s vs cue {ln['at']:.2f}s (tol {q['sync_tolerance_s']}s)"))
        out.append(Result(f"audio.fit.{ln['id']}", ln["end"] <= ln["until"] + 1e-6,
                          f"line ends {ln['end']:.2f}s, window closes {ln['until']:.2f}s"))
        # music stem is mixed at music_gain_db and ducked by duck_db under speech (assemble.mix_audio): compare levels as mixed
        nl = _rms_db(seg)
        ml = _rms_db(music[a0 + int(H * nsr):a1 + int(H * nsr)]) + a.get("music_gain_db", 0.0) - a.get("duck_db", 10.0)
        out.append(Result(f"audio.music_under_voice.{ln['id']}", nl - ml >= 8.0,
                          f"narration {nl:.1f} dB vs music-in-mix {ml:.1f} dB (stem {a.get('music_gain_db', 0.0):+.0f} dB gain, -{a.get('duck_db', 10.0):.0f} dB duck); need ≥8 dB margin", "WARN"))
        # voice-over integrity: every sentence present, plausible pace, no unexpected silence inside the line
        words = len(re.findall(r"[A-Za-z0-9']+", ln.get("text", "")))
        wps = words / max(ln["dur"], 1e-6)
        out.append(Result(f"audio.voice_pace.{ln['id']}", 1.2 <= wps <= 5.0 and ln["dur"] > 0.3,
                          f"{words} words in {ln['dur']:.2f}s = {wps:.2f} w/s (expect 1.2-5.0: truncated/empty/garbled narration otherwise)"))
        env = np.abs(seg)
        win = int(0.05 * nsr)
        if len(env) > 4 * win:
            fr = np.array([env[i:i + win].max() for i in range(0, len(env) - win, win)])
            quiet = fr < 0.01
            run = best = 0
            for qv in quiet[1:-1] if len(quiet) > 2 else []:
                run = run + 1 if qv else 0
                best = max(best, run)
            out.append(Result(f"audio.line_silence.{ln['id']}", best * 0.05 <= 1.2,
                              f"longest silence inside line {best * 0.05:.2f}s (max 1.2s)", "WARN"))
    # dead air: gaps between consecutive lines
    gaps = [(b["at"] - a["end"]) for a, b in zip(tj["lines"], tj["lines"][1:])]
    out.append(Result("audio.dead_air", max(gaps) <= 2.5, f"longest narration gap {max(gaps):.2f}s (max 2.5s)", "WARN"))
    out.append(Result("audio.opening_hook", tj["lines"][0]["at"] <= 1.0, f"first narration at {tj['lines'][0]['at']}s (hook needs ≤1.0s)", "WARN"))
    # hook (first seconds of the export): question text present, voiced, fits, and audible in the final mix
    hk = tj.get("hook")
    out.append(Result("hook.present", bool(hk) and H > 0, f"hook '{hk['text']}'" if hk else f"no hook question (episode.toml `hook = ...`; then scripts/mb voice + assemble)"))
    if hk:
        out.append(Result("hook.fit", hk["end"] <= H - 0.25 and len(hk["text"].split()) <= 8,
                          f"hook voice {hk['at']:.2f}-{hk['end']:.2f}s inside {H}s hook; {len(hk['text'].split())} words (max 8)"))
        mixed, msr = _wav_from_video(path)
        seg = mixed[:int(H * msr)]
        out.append(Result("hook.audible", _rms_db(seg) > -40.0 and float(np.max(np.abs(seg))) > 0.05,
                          f"hook mix RMS {_rms_db(seg):.1f} dB, peak {float(np.max(np.abs(seg))):.2f}"))
    # voice identity: provider/profile recorded; approval state surfaced
    out.append(Result("audio.voice_profile", True,
                      f"profile {tj['voice_profile']} v{tj['profile_version']} provider={tj['provider']} approved={tj['approved']}",
                      "INFO"))
    if not tj["approved"]:
        out.append(Result("audio.voice_approved", False,
                          "narrator voice is PROVISIONAL (not the specified Asian-woman voice): audition a cloud voice, then set approved=true in config/voice_profile.toml",
                          "WARN"))
    out += check_voice_fingerprint(vd / "narration.wav", ep)
    return out


def voice_fingerprint(wav: Path) -> dict:
    """Cheap, provider-independent identity signature: median F0 and spectral centroid of voiced frames."""
    x, sr = _wav(wav)
    n = 2048
    f0s, cents = [], []
    for i in range(0, len(x) - n, n):
        fr = x[i:i + n]
        if np.sqrt(np.mean(fr ** 2)) < 0.02:
            continue
        ac = np.correlate(fr, fr, "full")[n - 1:]
        lo, hi = int(sr / 400), int(sr / 70)
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] / (ac[0] + 1e-9) > 0.4:
            f0s.append(sr / k)
        sp = np.abs(np.fft.rfft(fr * np.hanning(n)))
        cents.append(float((sp * np.fft.rfftfreq(n, 1 / sr)).sum() / (sp.sum() + 1e-9)))
    return {"f0_median": float(np.median(f0s)) if f0s else 0.0, "centroid_median": float(np.median(cents)) if cents else 0.0}


def check_voice_fingerprint(wav: Path, ep: str) -> list[Result]:
    from pipeline.common.config import ROOT
    ref = ROOT / "config" / "voice_fingerprint.json"
    fp = voice_fingerprint(wav)
    if not ref.exists():
        return [Result("audio.voice_consistency", True, f"no baseline yet (this episode: {fp}); baseline saved on `scripts/mb qc --set-voice-baseline`", "INFO", fp)]
    base = json.loads(ref.read_text())
    d_f0 = abs(fp["f0_median"] - base["f0_median"]) / max(base["f0_median"], 1)
    d_c = abs(fp["centroid_median"] - base["centroid_median"]) / max(base["centroid_median"], 1)
    ok = d_f0 < 0.12 and d_c < 0.18
    return [Result("audio.voice_consistency", ok, f"F0 Δ{d_f0:.1%} centroid Δ{d_c:.1%} vs baseline (limits 12% / 18%)", value=fp)]


# ------------------------------------------------------------------ EDITORIAL / PIPELINE
def check_editorial(ep: str) -> list[Result]:
    cfg = episode_config(ep)
    prof = json.loads((episode_dir(ep) / "voice" / "timing.json").read_text())
    out = []
    words = sum(len(l["text"].split()) for l in prof["lines"])
    speech = sum(l["dur"] for l in prof["lines"])
    wps = words / speech
    from pipeline.voice.tts import load_profile
    lo, hi = load_profile()["profile"]["speaking_rate_wps"]
    out.append(Result("editorial.pacing", lo - 0.4 <= wps <= hi + 0.4, f"{wps:.2f} words/s while speaking (profile {lo}-{hi}); {words} words", "WARN"))
    out.append(Result("editorial.learning_objective", bool(cfg.get("learning_objective")) and bool(cfg.get("claim_check")),
                      "learning objective + claim check present", "FAIL"))
    last = prof["lines"][-1]
    out.append(Result("editorial.ending", last["end"] >= 40.0 and last["end"] <= 44.9, f"takeaway ends at {last['end']}s", "WARN"))
    out.append(Result("editorial.status", cfg.get("status") != "test-production", "episode status is 'test-production' (prototype characters, provisional voice): not a release candidate", "INFO"))
    return out


def check_scene_validation(ep: str) -> list[Result]:
    out = []
    d = episode_dir(ep) / "scenes"
    for p in sorted(d.glob("scene_*.validation.json")):
        j = json.loads(p.read_text())
        out.append(Result(f"scene.{p.stem.split('.')[0]}", not j["issues"], "geometry/camera/ground-contact checks clean" if not j["issues"] else "; ".join(j["issues"][:3])))
    if not out:
        out.append(Result("scene.validation", False, "no scene validation reports: run scripts/mb scenes"))
    return out


def run_all(ep: str, video: Path) -> dict:
    results: list[Result] = []
    results += check_video(video)
    if results and all(r.passed for r in results[:1]) or any(r.name == "video.frames" for r in results):
        results += check_black_and_freeze(video)
        results += check_visual(video, ep)
        results += check_audio(video, ep)
    results += check_editorial(ep)
    results += check_scene_validation(ep)
    fails = [r for r in results if not r.passed and r.severity == "FAIL"]
    warns = [r for r in results if not r.passed and r.severity == "WARN"]
    rep = {"episode": ep, "video": str(video), "complete": not fails, "fail_count": len(fails), "warn_count": len(warns),
           "results": [dict(asdict(r), level=r.level()) for r in results]}
    qd = episode_dir(ep) / "qc"
    qd.mkdir(exist_ok=True)
    (qd / "qc_report.json").write_text(json.dumps(rep, indent=1, default=str))
    lines = [f"# QC report — {ep}", "", f"**Result: {'PASS — episode may be marked complete' if not fails else 'FAIL — not complete'}**  "
             f"({len(fails)} fail, {len(warns)} warn)", "", "| level | check | detail |", "|---|---|---|"]
    for r in results:
        lines.append(f"| {r.level()} | `{r.name}` | {str(r.message).replace('|', '/')} |")
    (qd / "qc_report.md").write_text("\n".join(lines) + "\n")
    return rep
