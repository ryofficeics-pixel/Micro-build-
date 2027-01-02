"""Rigid-body dynamics of a human motion (MuJoCo inverse dynamics).

Input:  rest joint frames {bone: 4x4} and per-frame world matrices {bone: (F,4,4)} in metres, z up, rest pose facing -y.
Output: joint moments, ground reaction, centre of pressure, balance margin, muscle-group effort.
Segment masses: de Leva (1996) adjusted Zatsiorsky-Seluyanov, percent of body mass. Strength limits are rounded typical adult values,
used only to scale effort 0..1; they are not measurements of a person."""
import math
import numpy as np
import mujoco
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import nnls
from scipy.spatial import ConvexHull

G = 9.81
# segment: (parent, joint bone, distal bone, rotation bone, mass% male, female, CoM fraction m, f, gyration radii transverse, longitudinal)
SEG = {
    'pelvis':  (None, 'pelvis', 'spine_01', 'pelvis', 11.17, 12.47, .50, .50, .60, .55),
    'abdomen': ('pelvis', 'spine_01', 'spine_03', 'spine_02', 16.33, 14.65, .50, .50, .45, .45),
    'thorax':  ('abdomen', 'spine_03', 'neck_01', 'spine_03', 15.96, 15.45, .50, .50, .50, .46),
    'head':    ('thorax', 'neck_01', 'head', 'head', 6.94, 6.68, 1.35, 1.35, .80, .70),
}
for _s in 'lr':
    SEG.update({
        'clavicle_' + _s: ('thorax', 'clavicle_' + _s, 'upperarm_' + _s, 'clavicle_' + _s, .05, .05, .5, .5, .3, .2),
        'upperarm_' + _s: ('clavicle_' + _s, 'upperarm_' + _s, 'lowerarm_' + _s, 'upperarm_' + _s, 2.71, 2.55, .5772, .5754, .277, .158),
        'lowerarm_' + _s: ('upperarm_' + _s, 'lowerarm_' + _s, 'hand_' + _s, 'lowerarm_' + _s, 1.62, 1.38, .4574, .4559, .271, .121),
        'hand_' + _s: ('lowerarm_' + _s, 'hand_' + _s, 'middle_01_' + _s, 'hand_' + _s, .61, .56, .79, .7474, .57, .40),
        'thigh_' + _s: ('pelvis', 'thigh_' + _s, 'calf_' + _s, 'thigh_' + _s, 14.16, 14.78, .4095, .3612, .329, .149),
        'calf_' + _s: ('thigh_' + _s, 'calf_' + _s, 'foot_' + _s, 'calf_' + _s, 4.33, 4.81, .4395, .4352, .251, .102),
        'foot_' + _s: ('calf_' + _s, 'foot_' + _s, 'ball_' + _s, 'foot_' + _s, 1.37, 1.29, .45, .45, .60, .30),
    })
# muscle group: (segment whose proximal joint is loaded, axis sign in rest frame (x = lateral) or None = magnitude, limit N*m per kg)
MUSCLE = {}
for _s in 'lr':
    MUSCLE.update({'quads_' + _s: ('calf_' + _s, -1, 3.0), 'hamstrings_' + _s: ('calf_' + _s, 1, 1.6), 'glutes_' + _s: ('thigh_' + _s, 1, 3.2),
                   'calves_' + _s: ('foot_' + _s, 1, 2.2), 'deltoid_' + _s: ('upperarm_' + _s, None, 1.1), 'biceps_' + _s: ('lowerarm_' + _s, None, .95)})
MUSCLE['back'] = ('abdomen', -1, 4.0)


def _quat(R):
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, np.ascontiguousarray(R, dtype=float).ravel())
    return q


class Body:
    def __init__(self, rest, mass=75., female=False):
        self.rest = {k: np.asarray(v, float) for k, v in rest.items()}
        self.mass = mass
        p = lambda b: self.rest[b][:3, 3]
        tot = sum(v[5 if female else 4] for v in SEG.values())
        kids = {k: [c for c, v in SEG.items() if v[0] == k] for k in SEG}
        f = lambda a: ' '.join('%.6f' % x for x in a)

        def xml(name, origin):
            par, j, dist, _, mm, mf, cm, cf, rt, rl = SEG[name]
            a, b = p(j), p(dist)
            L = np.linalg.norm(b - a)
            m = (mf if female else mm) / tot * mass
            z = (b - a) / L
            x = np.cross(z, [0, 1, 0] if abs(z[1]) < .9 else [1, 0, 0]); x /= np.linalg.norm(x)
            q = _quat(np.stack([x, np.cross(z, x), z], 1))
            It, Il = m * (rt * L) ** 2, m * (rl * L) ** 2
            Il = min(Il, 1.99 * It)
            joint = '<freejoint/>' if par is None else f'<joint name="{name}" type="ball"/>'
            return (f'<body name="{name}" pos="{f(a - origin)}">{joint}<inertial pos="{f((b - a) * (cf if female else cm))}" quat="{f(q)}" '
                    f'mass="{m:.5f}" diaginertia="{It:.6f} {It:.6f} {Il:.6f}"/>' + ''.join(xml(c, a) for c in kids[name]) + '</body>')
        self.xml = f'<mujoco><option gravity="0 0 -{G}"/><worldbody>{xml("pelvis", np.zeros(3))}</worldbody></mujoco>'
        self.m = mujoco.MjModel.from_xml_string(self.xml)
        self.d = mujoco.MjData(self.m)
        self.bid = {k: self.m.body(k).id for k in SEG}
        self.dof = {k: self.m.body(k).dofadr[0] for k in SEG}

    # ---- kinematics
    def qpos(self, W):
        """world bone matrices -> generalised coordinates (rotation relative to rest)"""
        F = len(W['pelvis'])
        R = {k: np.einsum('fij,jk->fik', W[v[3]][:, :3, :3], self.rest[v[3]][:3, :3].T) for k, v in SEG.items()}
        for k in R:
            u, _, vt = np.linalg.svd(R[k]); R[k] = u @ vt
        Q = np.zeros((F, self.m.nq)); Q[:, :3] = W['pelvis'][:, :3, 3]
        for k, v in SEG.items():
            adr = self.m.jnt_qposadr[self.m.body(k).jntadr[0]] + (3 if v[0] is None else 0)
            rel = R[k] if v[0] is None else np.einsum('fji,fjk->fik', R[v[0]], R[k])
            q = np.array([_quat(r) for r in rel])
            for i in range(1, F):
                if q[i] @ q[i - 1] < 0: q[i] *= -1
            Q[:, adr:adr + 4] = q
        return Q

    def analyse(self, W, fps, feet, contact, load=0., load_pts=None, seat=None, smooth=.026):
        """feet: {'l': (n,3) sole points in rest world coords, 'r': ...}; contact: {'l': (F,) bool, 'r': ...}
        load kg carried while load_pts (F,) bool is true, shared by both hands; seat: optional (F,) bool, chair under the pelvis."""
        m, d = self.m, self.d
        Q = self.qpos(W); F = len(Q); dt = 1 / fps
        Q = gaussian_filter1d(Q, max(smooth * fps, .3), axis=0, mode='nearest')
        for i in range(F): mujoco.mj_normalizeQuat(m, Q[i])
        V = np.zeros((F, m.nv))
        for i in range(F):
            a, b = max(i - 1, 0), min(i + 1, F - 1)
            mujoco.mj_differentiatePos(m, V[i], (b - a) * dt, Q[a], Q[b])
        A = np.gradient(V, dt, axis=0)
        hands = [self.bid['hand_l'], self.bid['hand_r']]
        hp = np.zeros((F, 2, 3)); com = np.zeros((F, 3)); pos = {k: np.zeros((F, 3)) for k in SEG}
        for i in range(F):
            d.qpos[:] = Q[i]; mujoco.mj_kinematics(m, d); mujoco.mj_comPos(m, d)
            hp[i] = d.xipos[hands]; com[i] = d.subtree_com[self.bid['pelvis']]
            for k in SEG: pos[k][i] = d.xpos[self.bid[k]]
        ha = np.gradient(np.gradient(gaussian_filter1d(hp, max(smooth * fps, .3), axis=0), dt, axis=0), dt, axis=0)
        on = np.zeros(F) if load_pts is None else gaussian_filter1d(np.asarray(load_pts, float), .06 * fps)
        out = dict(com=com, pos=pos, moment={k: np.zeros((F, 3)) for k in SEG if k != 'pelvis'}, grf=np.zeros((F, 3)), cop=np.full((F, 3), np.nan),
                   margin=np.full(F, np.nan), foot_force={s: np.zeros((F, 3)) for s in 'lr'}, foot_cop={s: np.full((F, 3), np.nan) for s in 'lr'},
                   seat_force=np.zeros(F), residual_force=np.zeros(F), residual_moment=np.zeros(F), spine_axial=np.zeros(F))
        jp = np.zeros((3, m.nv)); solepts = {s: feet[s] - self.rest['foot_' + s][:3, 3] for s in 'lr'}
        for i in range(F):
            d.qpos[:], d.qvel[:], d.qacc[:] = Q[i], V[i], A[i]
            mujoco.mj_inverse(m, d); tau = d.qfrc_inverse.copy()
            above = np.zeros(3)
            for h in (0, 1):
                f = -.5 * load * on[i] * (ha[i, h] + [0, 0, G])
                mujoco.mj_jac(m, d, jp, None, hp[i, h], hands[h]); tau -= jp.T @ f; above += f
            Fr = tau[:3].copy(); Mo = d.xmat[self.bid['pelvis']].reshape(3, 3) @ tau[3:6]; o = d.xpos[self.bid['pelvis']].copy()
            out['grf'][i] = Fr
            pts, bod = [], []
            for s in 'lr':
                if contact[s][i]:
                    b = self.bid['foot_' + s]; X = d.xpos[b] + solepts[s] @ d.xmat[b].reshape(3, 3).T
                    X = X[X[:, 2] < X[:, 2].min() + .025]
                    pts += list(X); bod += ['foot_' + s] * len(X)
            if seat is not None and seat[i]:
                Rp = d.xmat[self.bid['pelvis']].reshape(3, 3); base = o + Rp @ np.array([0, .03, -.09])
                for x in (-.06, .06):
                    for y in (-.05, .09): pts.append(base + Rp @ np.array([x, y, 0])); bod.append('pelvis')
            if len(pts) and Fr[2] > .05 * self.mass * G:
                P = np.array(pts); r = P - o; zf = P[:, 2].mean()
                rz = zf - o[2]; cx = o[0] + (rz * Fr[0] - Mo[1]) / Fr[2]; cy = o[1] + (Mo[0] + rz * Fr[1]) / Fr[2]
                out['cop'][i] = cx, cy, zf
                # non-negative vertical forces at the contact points reproducing total force and moment, tangential shared in proportion
                n = len(P); w = 20.
                S = np.vstack([np.ones(n) * w, (P[:, 0] - cx) * w, (P[:, 1] - cy) * w, np.eye(n) * .02]); y = np.concatenate([[Fr[2] * w, 0, 0], np.full(n, .02 * Fr[2] / n)])
                fz, _ = nnls(S, y); share = fz / max(fz.sum(), 1e-9); f = np.column_stack([share * Fr[0], share * Fr[1], fz])
                for k in range(n):
                    mujoco.mj_jac(m, d, jp, None, P[k], self.bid[bod[k]]); tau -= jp.T @ f[k]
                    if bod[k] == 'pelvis': out['seat_force'][i] += fz[k]
                for s in 'lr':
                    q = [k for k in range(n) if bod[k] == 'foot_' + s]
                    if q: out['foot_force'][s][i] = f[q].sum(0); out['foot_cop'][s][i] = (P[q] * fz[q, None]).sum(0) / max(fz[q].sum(), 1e-9)
                out['margin'][i] = _margin(P[:, :2], np.array([cx, cy]))
            out['residual_force'][i] = np.linalg.norm(tau[:3]); out['residual_moment'][i] = np.linalg.norm(tau[3:6])
            for k in out['moment']: out['moment'][k][i] = tau[self.dof[k]:self.dof[k] + 3]
            up = [k for k in SEG if k in ('abdomen', 'thorax', 'head') or k[:4] in ('clav', 'uppe', 'lowe', 'hand')]
            mu = sum(m.body_mass[self.bid[k]] for k in up); ax = d.xmat[self.bid['abdomen']].reshape(3, 3)[:, 2]
            out['spine_axial'][i] = (np.array([0, 0, mu * G]) - above) @ ax
        out['effort'] = self.effort(out['moment'])
        # back: extensor muscles act on a ~6 cm lever arm, so spine compression ~ moment / 0.06 + axial load (estimate)
        out['spine_compression'] = np.clip(-out['moment']['abdomen'][:, 0], 0, None) / .06 + out['spine_axial']
        return out

    def effort(self, mom):
        e = {}
        for k, (seg, sign, lim) in MUSCLE.items():
            v = np.linalg.norm(mom[seg], axis=1) if sign is None else np.clip(sign * mom[seg][:, 0], 0, None)
            e[k] = v / (lim * self.mass)
        return e


def _hull(P):
    try: return P[ConvexHull(P).vertices]
    except Exception: return P


def _margin(P, c):
    """signed distance (m) from c to the edge of the support polygon; negative = outside = falling"""
    H = _hull(P)
    if len(H) < 3: return -float(np.min(np.linalg.norm(P - c, axis=1)))
    a, b = H, np.roll(H, -1, 0); e = b - a; n = np.column_stack([e[:, 1], -e[:, 0]]); n /= np.linalg.norm(n, axis=1)[:, None]
    s = np.einsum('ij,ij->i', c - a, n)
    if s.max() <= 0: return float(-s.max())
    t = np.clip(np.einsum('ij,ij->i', c - a, e) / np.einsum('ij,ij->i', e, e), 0, 1)
    return -float(np.linalg.norm(a + t[:, None] * e - c, axis=1).min())


def balance_shift(cop, polygons, com_z, fps, inset=.015, iters=60, max_shift=.08):
    """Smallest smooth horizontal centre-of-mass shift that brings the centre of pressure back over the feet (cart-table model).
    polygons: per frame (n,2) support points or None when airborne. -> (F,2) shift to add to the pelvis path."""
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    F = len(cop); D2 = sp.diags([1., -2., 1.], [-1, 0, 1], shape=(F, F)).tolil(); D2[0, :] = 0; D2[-1, :] = 0; D2 = D2.tocsr() * fps ** 2
    h = np.nan_to_num(com_z, nan=.9); Z = sp.identity(F) - sp.diags(h / G) @ D2; w = np.array([0. if p is None or np.isnan(c[0]) else 1. for p, c in zip(polygons, cop)])
    x = np.zeros((F, 2)); solve = sl.factorized((Z.T @ sp.diags(w) @ Z + 2e-3 * sp.identity(F) + 2e-5 * D2.T @ D2).tocsc()); c0 = np.nan_to_num(cop[:, :2])
    for _ in range(iters):
        z = c0 + Z @ x; t = z.copy()
        for i in np.where(w > 0)[0]: t[i] = _project(polygons[i], z[i], inset)
        x = np.column_stack([solve(Z.T @ (w * (t[:, k] - c0[:, k]))) for k in (0, 1)])
    r = np.linalg.norm(x, axis=1); return x * np.minimum(1, max_shift / np.maximum(r, 1e-9))[:, None]


def _project(P, c, inset):
    H = _hull(P); g = H.mean(0); r = np.linalg.norm(H - g, axis=1)[:, None]; H = g + (H - g) * np.clip(1 - inset / np.maximum(r, 1e-6), .1, 1)
    if len(H) >= 3 and _margin(H, c) >= 0: return c
    a, b = H, np.roll(H, -1, 0); e = b - a; t = np.clip(np.einsum('ij,ij->i', c - a, e) / np.maximum(np.einsum('ij,ij->i', e, e), 1e-12), 0, 1); q = a + t[:, None] * e
    return q[np.argmin(np.linalg.norm(q - c, axis=1))]
