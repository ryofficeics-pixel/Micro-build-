"""Headless scene builder. Usage (any python with bpy):
   python pipeline/blender/build_scene.py --episode episode-001 --scene 2 [--out path.blend]
Loads episodes/<ep>/scenes.py, calls build(ctx) for the scene, validates, saves a .blend + validation JSON.
"""
from __future__ import annotations
import argparse, importlib.util, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import bpy
from pipeline.blender import bl, validate
from pipeline.common.config import episode_config, episode_dir, validate_episode


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", required=True)
    ap.add_argument("--scene", type=int, required=True, help="1-based scene index")
    ap.add_argument("--out")
    a = ap.parse_args(argv if argv is not None else sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else None)
    cfg = episode_config(a.episode)
    errs = validate_episode(cfg)
    if errs:
        sys.exit("episode.toml invalid:\n  " + "\n  ".join(errs))
    sc = cfg["scene"][a.scene - 1]
    spec = importlib.util.spec_from_file_location("ep_scenes", episode_dir(a.episode) / "scenes.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fn = getattr(mod, f"scene_{a.scene}", None)
    if fn is None:
        sys.exit(f"{a.episode}/scenes.py has no scene_{a.scene}()")
    bl.reset_scene()
    s = bpy.context.scene
    s.frame_start, s.frame_end = sc["start_frame"], sc["start_frame"] + sc["frames"] - 1
    ctx = dict(cfg=cfg, scene=sc, start=sc["start_frame"], frames=sc["frames"], index=a.scene)
    fn(ctx)
    out = Path(a.out or episode_dir(a.episode) / "scenes" / f"scene_{a.scene:02d}.blend")
    out.parent.mkdir(parents=True, exist_ok=True)
    report = validate.validate_scene(ctx)
    bpy.ops.wm.save_as_mainfile(filepath=str(out))
    rp = out.with_suffix(".validation.json")
    rp.write_text(json.dumps(report, indent=1))
    print(f"[build_scene] scene {a.scene} -> {out}  issues={len(report['issues'])}")
    for i in report["issues"]:
        print("  ISSUE:", i)
    return 0 if not report["issues"] else 3


if __name__ == "__main__":
    sys.exit(main())
