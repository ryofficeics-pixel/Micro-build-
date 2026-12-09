"""Post-production with ffmpeg only: frames -> video, audio mix (duck + loudnorm), captions, exact 45 s mux."""
from __future__ import annotations
import json, os, subprocess, sys
from pathlib import Path
from pipeline.common.config import pipeline_config, mode_config, episode_dir, episode_config, load_toml, ROOT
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
    dur = cfg["output"]["duration_s"]
    fc = (f"[0:a]{chain},apad=whole_dur={dur}[nar];"
          f"[1:a]volume=1.0,apad=whole_dur={dur}[sfx];"
          f"[2:a]volume={a['music_gain_db']}dB,apad=whole_dur={dur}[mus];"
          f"[nar]asplit=2[nar_a][nar_sc];"
          f"[mus][nar_sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400:makeup=1[mducked];"
          f"[nar_a][sfx][mducked]amix=inputs=3:normalize=0:duration=longest[mix];"
          f"[mix]loudnorm=I={a['target_lufs']}:TP={a['true_peak_db']}:LRA=7,aresample={cfg['output']['audio_sample_rate']},"
          f"atrim=0:{dur},asetpts=N/SR/TB,aformat=channel_layouts=stereo[out]")
    run(["ffmpeg", "-y", "-v", "error", "-i", d / "narration.wav", "-i", d / "sfx.wav", "-i", d / "music.wav",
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
    fade_start = (o["frames"] - 8) / o["fps"]
    ass = (fin / "captions.ass").resolve()
    vf = (f"scale={o['width']}:{o['height']}:flags=lanczos,setsar=1,ass={ass},"
          f"fade=t=out:st={fade_start:.4f}:d={8 / o['fps']:.4f},format={o['pix_fmt']}")
    run(["ffmpeg", "-y", "-v", "error", "-framerate", str(o["fps"]), "-start_number", "0", "-i", frames / "frame_%05d.png",
         "-i", mix, "-vf", vf, "-frames:v", str(o["frames"]), "-r", str(o["fps"]),
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-profile:v", "high", "-movflags", "+faststart",
         "-c:a", "aac", "-b:a", "192k", "-t", str(o["duration_s"]), out])
    return out
