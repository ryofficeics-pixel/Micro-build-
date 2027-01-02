"""clip (.npz from pipeline/v2/mocap.py) -> our human: retarget, joint audit, inverse dynamics, balance correction.
usage: MB_V2_WORK=<work dir with v2/<clip>.npz> python solve.py human.blend clip out.npz [--load kg]"""
import sys, os, math, pathlib, argparse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import bpy
import numpy as np
from pipeline.human import biomech, limits
from pipeline.v2 import motion


def rig(path):
    bpy.ops.wm.open_mainfile(filepath=path); arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    body = next(o for o in bpy.data.objects if o.type == 'MESH' and o.data.shape_keys and 'mus_quads_l' in o.data.shape_keys.key_blocks)
    bpy.context.view_layer.update(); MW = np.array(arm.matrix_world); rest = {b.name: MW @ np.array(b.matrix_local) for b in arm.data.bones}
    # sole outline per foot from the skin mesh
    ev = body.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; V = np.empty(len(ev.vertices) * 3, np.float32); ev.vertices.foreach_get('co', V)
    V = V.reshape(-1, 3) @ np.array(body.matrix_world)[:3, :3].T + np.array(body.matrix_world)[:3, 3]; feet = {}; low = V[:, 2].min(); motion.SOLE[arm.name] = float(low); motion.PTS[arm.name] = {}
    for s, g in (('l', 1), ('r', -1)):
        an = rest['foot_' + s][:3, 3]; q = V[(V[:, 0] * g > .01) & (V[:, 2] < low + .02)]; pts = [q[np.argmax((q - an) @ np.array([math.cos(t), math.sin(t), z]))] for t in np.linspace(0, 2 * math.pi, 16, endpoint=False) for z in (-.35, -1.2)]
        feet[s] = np.unique(np.array(pts), axis=0); motion.PTS[arm.name][s] = feet[s] - an
    return arm, rest, feet


def contacts(W, rest, feet, fps):
    """foot is loaded when some sole point is within 18 mm of the floor and the foot is slow"""
    c = {}; zall = []
    for s in 'lr':
        R = np.einsum('fij,jk->fik', W['foot_' + s][:, :3, :3], np.asarray(rest['foot_' + s])[:3, :3].T); p = np.einsum('fij,nj->fni', R, feet[s] - rest['foot_' + s][:3, 3]) + W['foot_' + s][:, None, :3, 3]
        z = p[:, :, 2]; i = z.argmin(1); v = np.linalg.norm(np.gradient(p, 1 / fps, axis=0), axis=2)[np.arange(len(z)), i]; c[s] = (z.min(1) < .018) & (v < .9)
    return c


def solve(path, clip, load=0., mass=75., start=0, n=None, heading=0., seat_z=None, fix=True):
    arm, rest, feet = rig(path); mc = motion.Mocap(clip); fps = motion.FPS; N = n or len(mc.P) - 2 - start
    run = lambda **k: motion.retarget(arm, mc, start, N, 0, 0, heading=heading, **k)[0]
    par = {b.name: b.parent.name for b in arm.data.bones if b.parent}
    stack = lambda P: limits.constrain({b: np.stack([f[b] for f in P]) for b in P[0]}, rest, par)
    W = stack(run()); body = biomech.Body(rest, mass)
    hz = (W['hand_l'][:, 2, 3] + W['hand_r'][:, 2, 3]) / 2
    held = np.zeros(N, bool)
    if load:      # the box is held from the lowest hand point until it is set down (hands stop being level with each other or the clip ends)
        lo = int(hz.argmin()); sep = np.linalg.norm(W['hand_l'][:, :3, 3] - W['hand_r'][:, :3, 3], axis=1); ok = np.abs(sep - sep[lo]) < .12
        e = lo
        while e + 1 < N and ok[e + 1]: e += 1
        held[lo:e + 1] = True

    def study(W):
        seat = None if seat_z is None else W['pelvis'][:, 2, 3] < W['pelvis'][:, 2, 3].min() + seat_z
        con = contacts(W, rest, feet, fps); return body.analyse(W, fps, feet, con, load, held if load else None, seat), con, seat
    r, con, seat = study(W); before = r['margin'].copy(); moved = np.zeros((N, 2))
    if fix and seat is None and np.nanmin(before) < .01:
        poly = []
        for i in range(N):
            P = []
            for s in 'lr':
                if con[s][i]: R = W['foot_' + s][i, :3, :3] @ rest['foot_' + s][:3, :3].T; P.append(((feet[s] - rest['foot_' + s][:3, 3]) @ R.T + W['foot_' + s][i, :3, 3])[:, :2])
            poly.append(np.vstack(P) if P else None)
        moved = biomech.balance_shift(r['cop'], poly, r['com'][:, 2], fps); W = stack(run(root_shift=moved)); r, con, seat = study(W)
    return dict(W=W, rest=rest, res=r, contact=con, held=held, seat=seat, before=before, moved=moved, audit=limits.audit(W, rest), stretch=limits.bone_length_change(W, par), mass=mass, load=load, fps=fps)


def report(k, S):
    r = S['res']; bw = S['mass'] * 9.81; m = r['moment']; j = lambda a: float(np.max(np.linalg.norm(m[a], axis=1)))
    ok = ~np.isnan(r['margin']); print(f"== {k}: {len(r['com'])} frames, load {S['load']} kg")
    print(f"  bone length change {S['stretch'] * 100:.3f} %   joint range faults:", [(a, s, round(lo), round(hi), c) for a, s, lo, hi, _, c in S['audit'] if c] or 'none')
    print(f"  ground force peak {r['grf'][:, 2].max() / bw:.2f} BW, mean {r['grf'][:, 2].mean() / bw:.2f} BW, airborne frames {int((~(S['contact']['l'] | S['contact']['r'])).sum())}")
    if ok.any():
        b = S['before'][~np.isnan(S['before'])]; print(f"  balance: frames with pressure outside the feet {np.mean(b < 0) * 100:.0f} % -> {np.mean(r['margin'][ok] < 0) * 100:.0f} %, max hip shift {np.linalg.norm(S['moved'], axis=1).max() * 100:.1f} cm")
        print(f"  unexplained root force {np.median(r['residual_force'][ok]):.1f} N, moment {np.median(r['residual_moment'][ok]):.1f} N*m (median)")
    print(f"  peak moments N*m: knee {max(j('calf_l'), j('calf_r')):.0f}, hip {max(j('thigh_l'), j('thigh_r')):.0f}, ankle {max(j('foot_l'), j('foot_r')):.0f}, low back {j('abdomen'):.0f}; spine compression est. {r['spine_compression'].max():.0f} N")
    print('  peak effort', {a: round(float(v.max()), 2) for a, v in r['effort'].items() if a[-2:] != '_r'})


if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('blend'); a.add_argument('clip'); a.add_argument('out'); a.add_argument('--load', type=float, default=0); a.add_argument('--seat', type=float); a.add_argument('--start', type=int, default=0); a.add_argument('--n', type=int); a.add_argument('--heading', type=float, default=0, help='degrees'); a.add_argument('--no-balance', action='store_true', help='skip the hip shift (running, flight phases)')
    a = a.parse_args(); S = solve(a.blend, a.clip, a.load, start=a.start, n=a.n, seat_z=a.seat, heading=math.radians(a.heading), fix=not a.no_balance); report(a.clip, S); r = S['res']; F = {}
    for k, v in S['W'].items(): F['W_' + k] = v.astype(np.float32)
    for k, v in S['rest'].items(): F['R_' + k] = v
    for k, v in r['effort'].items(): F['e_' + k] = v
    for s in 'lr': F['ff_' + s] = r['foot_force'][s]; F['fc_' + s] = r['foot_cop'][s]
    np.savez_compressed(a.out, com=r['com'], cop=r['cop'], grf=r['grf'], margin=r['margin'], spine=r['spine_compression'], back=np.linalg.norm(r['moment']['abdomen'], axis=1), before=S['before'], cl=S['contact']['l'], cr=S['contact']['r'], held=S['held'], load=S['load'], mass=S['mass'], **F)
