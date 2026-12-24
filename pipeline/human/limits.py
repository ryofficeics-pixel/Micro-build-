"""Joint range-of-motion audit on world bone matrices (pure numpy). Limits: usual clinical active ranges plus a few degrees."""
import numpy as np

UP = np.array([0, 0, 1.]); FWD = np.array([0, -1., 0])
deg = np.degrees
LIMITS = {'hip flexion': (-32, 130), 'hip side': (-45, 45), 'knee flexion': (-5, 150), 'knee sideways': (-10, 10), 'knee twist': (-30, 30), 'ankle up/down': (-55, 32),
          'ankle twist': (-30, 30), 'ankle roll': (-25, 35), 'elbow flexion': (-8, 150), 'elbow sideways': (-12, 12), 'shoulder twist': (-100, 100), 'wrist bend': (0, 80), 'spine bend': (0, 95), 'neck bend': (0, 80)}


def _u(v): return v / (np.linalg.norm(v) + 1e-12)


def _twist(J, ax):
    """rotation of J (F,3,3) about ax, degrees"""
    w = np.sqrt(np.clip(1 + np.trace(J, axis1=1, axis2=2), 1e-12, None)) / 2
    v = np.stack([J[:, 2, 1] - J[:, 1, 2], J[:, 0, 2] - J[:, 2, 0], J[:, 1, 0] - J[:, 0, 1]], 1) / (4 * w[:, None])
    return (deg(2 * np.arctan2(v @ ax, w)) + 180) % 360 - 180


def angles(W, rest):
    """W {bone:(F,4,4)}, rest {bone:4x4} -> {(joint, side): (F,) degrees}"""
    D = lambda n: np.einsum('fij,jk->fik', W[n][:, :3, :3], np.asarray(rest[n])[:3, :3].T)
    rel = lambda p, c: np.einsum('fji,fjk->fik', D(p), D(c)); hd = lambda n: np.asarray(rest[n])[:3, 3]; out = {}
    for s, g in (('l', 1), ('r', -1)):
        k = '_' + s

        def hinge(p, c, e, fwd):
            v0, u0 = _u(hd(e) - hd(c)), _u(hd(c) - hd(p)); ax = _u(np.cross(u0, fwd)); q = _u(np.cross(ax, u0)); v = rel(p, c) @ v0
            return deg(np.arctan2(v @ q, v @ u0)), deg(np.arcsin(np.clip(v @ ax, -1, 1)))
        v0 = _u(hd('calf' + k) - hd('thigh' + k)); J = rel('pelvis', 'thigh' + k); v = J @ v0; ax = _u(np.cross(v0, FWD)); f0 = _u(np.cross(ax, v0))
        out['hip flexion', s] = deg(np.arctan2(v @ f0, v @ v0)); out['hip side', s] = deg(np.arcsin(np.clip(v @ np.array([g, 0, 0]), -1, 1)))
        out['knee flexion', s], out['knee sideways', s] = hinge('thigh' + k, 'calf' + k, 'foot' + k, -FWD)
        out['knee twist', s] = _twist(rel('thigh' + k, 'calf' + k), _u(hd('foot' + k) - hd('calf' + k)))
        J = rel('calf' + k, 'foot' + k); f = _u((hd('ball' + k) - hd('foot' + k)) * [1, 1, 0]); v = J @ f
        out['ankle up/down', s] = deg(np.arcsin(np.clip(v @ UP, -1, 1))); out['ankle twist', s] = _twist(J, UP)
        out['ankle roll', s] = deg(np.arcsin(np.clip((J @ UP) @ np.cross(UP, f), -1, 1)))
        out['elbow flexion', s], out['elbow sideways', s] = hinge('upperarm' + k, 'lowerarm' + k, 'hand' + k, FWD)
        out['shoulder twist', s] = _twist(rel('clavicle' + k, 'upperarm' + k), _u(hd('lowerarm' + k) - hd('upperarm' + k)))
        v0 = _u(hd('middle_01' + k) - hd('hand' + k)); out['wrist bend', s] = deg(np.arccos(np.clip(rel('lowerarm' + k, 'hand' + k) @ v0 @ v0, -1, 1)))
    for n, p, c in (('spine bend', 'pelvis', 'spine_03'), ('neck bend', 'spine_03', 'head')): out[n, ''] = deg(np.arccos(np.clip(rel(p, c)[:, 2, 2], -1, 1)))
    return out


def audit(W, rest):
    """-> list of (joint, side, min, max, limits, frames outside)"""
    r = []
    for (n, s), a in angles(W, rest).items():
        lo, hi = LIMITS[n]; r.append((n, s, float(a.min()), float(a.max()), (lo, hi), int(((a < lo) | (a > hi)).sum())))
    return r


def constrain(W, rest, parents, wrist=70., neck=60.):
    """Anatomical clean-up after retargeting; joint positions of the arm stay where the capture put them.
    Elbow: single-axis hinge, any off-axis bend becomes upper-arm rotation (as in a real shoulder). Wrist and neck: soft range limit."""
    from scipy.ndimage import gaussian_filter1d
    inv = np.linalg.inv; loc = {c: np.einsum('fij,fjk->fik', inv(W[p]), W[c]) for c, p in parents.items() if p in W and c in W}
    out = {k: v.copy() for k, v in W.items()}; hd = lambda n: np.asarray(rest[n])[:3, 3]; R0 = lambda n: np.asarray(rest[n])[:3, :3]
    nz = lambda a: a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-9)
    for s in 'lr':
        u, l, h = ('%s_%s' % (n, s) for n in ('upperarm', 'lowerarm', 'hand'))
        ud = nz(W[l][:, :3, 3] - W[u][:, :3, 3]); fd = nz(W[h][:, :3, 3] - W[l][:, :3, 3]); c = np.cross(ud, fd); bend = np.linalg.norm(c, axis=1)
        u0 = _u(hd(l) - hd(u)); a0 = _u(np.cross(u0, FWD)); Du = np.einsum('fij,jk->fik', W[u][:, :3, :3], R0(u).T); keep = np.einsum('fij,j->fi', Du, a0)
        w = np.clip((bend - np.sin(np.radians(8))) / np.sin(np.radians(17)), 0, 1)[:, None]      # nearly straight arm: axis undefined, keep the captured roll
        ax = gaussian_filter1d(nz(c) * w + keep * (1 - w) + keep * .02, 1.0, axis=0); ax = nz(ax - ud * np.sum(ax * ud, 1, keepdims=True))
        F0 = np.stack([u0, a0, np.cross(u0, a0)], 1); F1 = np.stack([ud, ax, np.cross(ud, ax)], 2); out[u][:, :3, :3] = np.einsum('fij,jk,kl->fil', F1, F0.T, R0(u))
        _swing(out, rest, l, h, _u(hd('middle_01_' + s) - hd(h)), wrist)
    _swing(out, rest, 'spine_03', 'neck_01', UP, neck * .5); _swing(out, rest, 'spine_03', 'head', UP, neck)
    fixed = {'upperarm_l', 'upperarm_r', 'lowerarm_l', 'lowerarm_r', 'hand_l', 'hand_r', 'neck_01', 'head'}
    for c, p in parents.items():        # rig order: parents first
        if c not in loc: continue
        if c in fixed:
            if c in ('neck_01', 'head'): out[c][:, :3, 3] = (out[p] @ (inv(np.asarray(rest[p])) @ np.asarray(rest[c])))[:, :3, 3]
        else: out[c] = np.einsum('fij,fjk->fik', out[p], loc[c])
    return out


def _swing(W, rest, p, c, v0, lim):
    """soft-limit the bend of c relative to p to lim degrees"""
    from scipy.spatial.transform import Rotation as Ro
    Dp, Dc = (np.einsum('fij,jk->fik', W[n][:, :3, :3], np.asarray(rest[n])[:3, :3].T) for n in (p, c)); J = np.einsum('fji,fjk->fik', Dp, Dc); v = J @ v0
    a = np.arccos(np.clip(v @ v0, -1, 1)); L = np.radians(lim); k = .7 * L; b = np.where(a > k, k + (L - k) * np.tanh((a - k) / (L - k)), a)
    ax = np.cross(v, v0); n = np.linalg.norm(ax, axis=1, keepdims=True); back = Ro.from_rotvec(ax / np.maximum(n, 1e-9) * (a - b)[:, None]).as_matrix()
    W[c][:, :3, :3] = np.einsum('fij,fjk,fkl,lm->fim', Dp, back, J, np.asarray(rest[c])[:3, :3])


def bone_length_change(W, parents):
    """largest relative change of any joint-to-joint distance (0 = rigid skeleton)"""
    m = 0.
    for c, p in parents.items():
        if p in W and c in W and c not in ('pelvis', 'Root', 'root'):
            d = np.linalg.norm(W[c][:, :3, 3] - W[p][:, :3, 3], axis=1)
            if d.mean() > .02: m = max(m, float(np.ptp(d) / d.mean()))
    return m
