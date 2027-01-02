"""Joint-range and balance check on every character of a finished shot. Shoes included; surface height taken from the lowest planted sole.
usage: python check_shot.py shot.blend [--mass Bob=80 Luna=58]"""
import sys, math, pathlib, argparse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import bpy
import numpy as np
from pipeline.human import biomech, limits

a = argparse.ArgumentParser(); a.add_argument('blend'); a.add_argument('--mass', nargs='*', default=['Bob=80', 'Luna=58']); a = a.parse_args(); MASS = dict(x.split('=') for x in a.mass)
bpy.ops.wm.open_mainfile(filepath=a.blend); s = bpy.context.scene; fps = s.render.fps; bad = 0
shoes = {}
for arm in [o for o in bpy.data.objects if o.type == 'ARMATURE']:
    o = next((o for o in bpy.data.objects if o.name.startswith(arm.name + '.') and 'boots' in o.name), None); V = np.array([o.matrix_world @ v.co for v in o.data.vertices]) if o else None; shoes[arm.name] = V
for o in bpy.data.objects:
    if o.type != 'ARMATURE': o.hide_viewport = True
F = range(s.frame_start, s.frame_end + 1)
for arm in [o for o in bpy.data.objects if o.type == 'ARMATURE']:
    B = arm.data.bones; MW = np.array(arm.matrix_world); rest = {b.name: MW @ np.array(b.matrix_local) for b in B}; W = {b.name: np.zeros((len(F), 4, 4)) for b in B}
    for i, f in enumerate(F):
        s.frame_set(f)
        for b in B: W[b.name][i] = MW @ np.array(arm.pose.bones[b.name].matrix)
    V = shoes[arm.name]; feet = {}; con = {}; low = V[:, 2].min()
    for sd, g in (('l', 1), ('r', -1)):
        q = V[(V[:, 0] * g > 0) & (V[:, 2] < low + .03)]; c = q.mean(0); feet[sd] = np.unique([q[np.argmax((q - c) @ np.array([math.cos(t), math.sin(t), -.4]))] for t in np.linspace(0, 2 * math.pi, 16, endpoint=False)], axis=0)
        R = np.einsum('fij,jk->fik', W['foot_' + sd][:, :3, :3], rest['foot_' + sd][:3, :3].T); p = np.einsum('fij,nj->fni', R, feet[sd] - rest['foot_' + sd][:3, 3]) + W['foot_' + sd][:, None, :3, 3]
        z = p[:, :, 2].min(1); k = p[:, :, 2].argmin(1); v = np.linalg.norm(np.gradient(p, 1 / fps, axis=0), axis=2)[np.arange(len(z)), k]; con[sd] = (z < np.percentile(z, 10) + .03) & (v < .9)
    r = biomech.Body(rest, float(MASS.get(arm.name, 75)), arm.name == 'Luna').analyse(W, fps, feet, con); m = float(MASS.get(arm.name, 75)) * 9.81; ok = ~np.isnan(r['margin'])
    faults = [(n, x, round(lo), round(hi), c) for n, x, lo, hi, _, c in limits.audit(W, rest) if c]; bad += len(faults)
    print(f"{arm.name}: joint faults {faults or 'none'}; ground force mean {r['grf'][:, 2].mean() / m:.2f} BW, peak {r['grf'][:, 2].max() / m:.2f}; frames off balance {np.mean(r['margin'][ok] < 0) * 100:.0f} % of {ok.sum()}, worst {np.nanmin(r['margin']) * 100:.0f} cm; knee moment {np.linalg.norm(r['moment']['calf_l'], axis=1).max():.0f} N*m")
print('FAULTS', bad)
