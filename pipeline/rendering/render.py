"""Frame renderer (bpy). Resumable: existing frames are skipped.
usage: python pipeline/rendering/render.py --blend scene.blend --out dir --mode A [--start N --end M]"""
from __future__ import annotations
import argparse, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import bpy
from pipeline.blender import stage


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--blend", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mode", default="A")
    ap.add_argument("--start", type=int)
    ap.add_argument("--end", type=int)
    ap.add_argument("--every", type=int, default=1, help="render every Nth frame (previews)")
    a = ap.parse_args()
    bpy.ops.wm.open_mainfile(filepath=a.blend)
    sc = bpy.context.scene
    f0, f1 = a.start or sc.frame_start, a.end or sc.frame_end
    s = stage.configure_render(a.mode, sc.frame_start, sc.frame_end)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    todo = [f for f in range(f0, f1 + 1, a.every) if not (out / f"frame_{f:05d}.png").exists()]
    print(f"[render] {a.blend} mode={a.mode} {len(todo)} frames to render ({f1 - f0 + 1 - len(todo)} already done)", flush=True)
    t0 = time.time()
    for i, f in enumerate(todo):
        s.frame_set(f)
        tmp = out / f".tmp_{f:05d}.png"
        s.render.filepath = str(tmp)
        bpy.ops.render.render(write_still=True)
        tmp.rename(out / f"frame_{f:05d}.png")          # atomic: a partial frame is never mistaken for done
        if i % 10 == 0:
            el = time.time() - t0
            print(f"[render] frame {f} ({i + 1}/{len(todo)}) {el / (i + 1):.1f}s/frame eta {el / (i + 1) * (len(todo) - i - 1) / 60:.1f} min", flush=True)
    print(f"[render] done in {(time.time() - t0) / 60:.1f} min", flush=True)


if __name__ == "__main__":
    main()
