"""Post-production with ffmpeg only: frames -> video, audio mix (duck + loudnorm), captions, exact 45 s mux."""
from __future__ import annotations
import json, os, subprocess, sys
from pathlib import Path
from pipeline.common.config import pipeline_config, mode_config, episode_dir, episode_config, load_toml, ROOT, totals
from pipeline.editing import subtitles


class AssembleError(RuntimeError):
    pass


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise AssembleError(f"command failed ({r.returncode}): {' '.join(map(str, cmd[:6]))} …\n{r.stderr[-1500:]}")
    return r


def link_frames(ep: str, mode: str) -> Path:
    """Contiguous global numbering already guaranteed by scene ranges; symlink all scene frames into one dir."""
    cfg = episode_config(ep)
    rdir = episode_dir(ep) / "renders" / mode
    allp = rdir / "all"
    allp.mkdir(parents=True, exist_ok=True)
    total = pipeline_config()["output"]["frames"]
    missing = []
    for sc_i, sc in enumerate(cfg["scene"], 1):
        for f in range(sc["start_frame"], sc["start_frame"] + sc["frames"]):
            src = rdir / f"scene_{sc_i:02d}" / f"frame_{f:05d}.png"
            if not src.exists():
                missing.append(f)
                continue
            dst = allp / f"frame_{f:05d}.png"
            if dst.is_symlink() or dst.exists():
                dst.unlink()
            dst.symlink_to(src.resolve())
    if missing:
        raise AssembleError(f"{len(missing)}/{total} frames missing from renders/{mode} (first: {missing[:5]}). "
                            f"Run: scripts/mb render {ep} --mode {mode}   (resumable)")
    return allp


def mix_audio(ep: str, out: Path):
    cfg = pipeline_config()
    a = cfg["audio"]
    d = episode_dir(ep) / "voice"
    from pipeline.voice.tts import load_profile
    chain = load_profile()["processing"]["chain"]
    t = totals()
    dur, H = t["total_s"], t["hook_s"]
    import json
    hook = json.loads((d / "timing.json").read_text()).get("hook") if H > 0 else None
    H = H if hook else 0.0                       # no hook line synthesized => legacy body-only mix
    dur = t["body_s"] + H
    ms = int(round(H * 1000))
    shift = f"adelay={ms}|{ms}," if ms else ""
    # narration + sfx are body-timeline stems -> delayed by the hook; music covers hook+body (built at total length)
    fc = (f"[0:a]{chain},{shift}apad=whole_dur={dur}[nar];"
          f"[1:a]volume=1.0,{shift}apad=whole_dur={dur}[sfx];"
          f"[2:a]volume={a['music_gain_db']}dB,apad=whole_dur={dur}[mus];")
    ins = ["-i", d / "narration.wav", "-i", d / "sfx.wav", "-i", d / "music.wav"]
    if hook:
        hms = int(round(hook["at"] * 1000))
        fc += f"[3:a]{chain},adelay={hms}|{hms},apad=whole_dur={dur}[hk];[nar][hk]amix=inputs=2:normalize=0:duration=longest[nar];"
        ins += ["-i", d / "hook.wav"]
    fc += (f"[nar]asplit=2[nar_a][nar_sc];"
           f"[mus][nar_sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400:makeup=1[mducked];"
           f"[nar_a][sfx][mducked]amix=inputs=3:normalize=0:duration=longest[mix];"
           f"[mix]loudnorm=I={a['target_lufs']}:TP={a['true_peak_db']}:LRA=7,alimiter=limit=0.78:level=disabled,aresample={cfg['output']['audio_sample_rate']},"
           f"atrim=0:{dur},asetpts=N/SR/TB,aformat=channel_layouts=stereo[out]")
    run(["ffmpeg", "-y", "-v", "error", *ins,
         "-filter_complex", fc, "-map", "[out]", "-ar", str(cfg['output']['audio_sample_rate']), out])


def assemble(ep: str, mode: str = "A") -> Path:
    cfg = pipeline_config()
    o = cfg["output"]
    d = episode_dir(ep)
    fin = d / "final"
    fin.mkdir(exist_ok=True)
    frames = link_frames(ep, mode)
    subtitles.build(ep)
    mix = fin / "mix.wav"
    mix_audio(ep, mix)
    out = fin / f"{ep}_{mode}.mp4"
    t = totals()
    hook = json.loads((d / "voice" / "timing.json").read_text()).get("hook") if t["hook_s"] > 0 else None
    hf = t["hook_frames"] if hook else 0
    tot_f, tot_s = t["body_frames"] + hf, (t["body_frames"] + hf) / o["fps"]
    fade_start = (tot_f - 8) / o["fps"]
    ass = (fin / "captions.ass").resolve()
    W, Hh, fps = o["width"], o["height"], o["fps"]
    tail = f"setsar=1,ass={ass},fade=t=out:st={fade_start:.4f}:d={8 / fps:.4f},format={o['pix_fmt']}"
    enc = ["-c:v", "libx264", "-preset", "medium", "-crf", "16", "-profile:v", "high", "-movflags", "+faststart",
           "-c:a", "aac", "-b:a", "192k"]
    if hf:
        # hook segment: first body frame held with a slow push-in (no extra 3D render); body follows unchanged
        zoom = f"zoompan=z='1+0.07*on/{hf}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{Hh}:fps={fps}"
        fc = (f"[0:v]scale={2 * W}:{2 * Hh}:flags=lanczos,{zoom},setsar=1,format={o['pix_fmt']}[hk];"
              f"[1:v]scale={W}:{Hh}:flags=lanczos,setsar=1,format={o['pix_fmt']}[body];"
              f"[hk][body]concat=n=2:v=1:a=0,{tail}[v]")
        run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", str(fps), "-t", f"{hf / fps:.4f}", "-i", frames / "frame_00000.png",
             "-framerate", str(fps), "-start_number", "0", "-i", frames / "frame_%05d.png", "-i", mix,
             "-filter_complex", fc, "-map", "[v]", "-map", "2:a", "-frames:v", str(tot_f), "-r", str(fps), *enc, "-t", f"{tot_s:.4f}", out])
    else:
        vf = f"scale={W}:{Hh}:flags=lanczos,{tail}"
        run(["ffmpeg", "-y", "-v", "error", "-framerate", str(fps), "-start_number", "0", "-i", frames / "frame_%05d.png",
             "-i", mix, "-vf", vf, "-frames:v", str(tot_f), "-r", str(fps), *enc, "-t", f"{tot_s:.4f}", out])
    return out
