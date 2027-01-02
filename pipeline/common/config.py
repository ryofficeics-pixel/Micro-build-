"""Config + path helpers. Stdlib only (tomllib)."""
from __future__ import annotations
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load_toml(path: Path) -> dict:
    with open(path, "rb") as f:
        return tomllib.load(f)


def pipeline_config() -> dict:
    cfg = load_toml(ROOT / "config" / "pipeline.toml")
    o = cfg["output"]
    if o["fps"] * o["duration_s"] != o["frames"]:
        raise ValueError(f"config: fps*duration ({o['fps']}*{o['duration_s']}) != frames ({o['frames']})")
    if o["width"] * 16 != o["height"] * 9:
        raise ValueError("config: output is not 9:16")
    return cfg


def totals(o: dict | None = None) -> dict:
    """Body (scene-tiled) vs final (hook + body) numbers. hook_s absent/0 => identical to the body contract."""
    o = o or pipeline_config()["output"]
    hook = float(o.get("hook_s", 0.0))
    hf = round(hook * o["fps"])
    return {"hook_s": hook, "hook_frames": hf, "body_s": o["duration_s"], "body_frames": o["frames"],
            "total_s": o["duration_s"] + hook, "total_frames": o["frames"] + hf}


def mode_config(mode: str) -> dict:
    cfg = pipeline_config()
    if mode not in cfg["modes"]:
        raise KeyError(f"unknown mode '{mode}'; choose from {list(cfg['modes'])}")
    return cfg["modes"][mode]


def character_spec(name: str) -> dict:
    return load_toml(ROOT / "characters" / name.lower() / "spec.toml")


def episode_dir(ep: str) -> Path:
    p = ROOT / "episodes" / ep
    if not p.is_dir():
        raise FileNotFoundError(f"episode '{ep}' not found at {p}; run: scripts/mb init-episode {ep}")
    return p


def episode_config(ep: str) -> dict:
    return load_toml(episode_dir(ep) / "episode.toml")


def validate_episode(cfg: dict) -> list[str]:
    """Return list of problems (empty == valid). Checks the 45 s / 1350-frame contract."""
    out = pipeline_config()["output"]
    errs: list[str] = []
    shots = cfg.get("scene", [])
    if not shots:
        return ["episode.toml has no [[scene]] entries"]
    pos = 0
    for i, s in enumerate(shots, 1):
        if s["start_frame"] != pos:
            errs.append(f"scene {i}: start_frame {s['start_frame']} != expected {pos} (gap/overlap)")
        if s["frames"] <= 0:
            errs.append(f"scene {i}: frames must be > 0")
        pos = s["start_frame"] + s["frames"]
    if pos != out["frames"]:
        errs.append(f"scenes total {pos} frames; required {out['frames']} ({out['duration_s']} s @ {out['fps']} fps)")
    return errs
