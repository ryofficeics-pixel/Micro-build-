import numpy as np, pytest
pytest.importorskip('mujoco'); pytest.importorskip('scipy')
from pipeline.human.biomech import Body, SEG, balance_shift, _margin, G

def skel():
    J = dict(pelvis=(0, 0, .95), spine_01=(0, 0, 1.05), spine_02=(0, 0, 1.15), spine_03=(0, 0, 1.27), neck_01=(0, 0, 1.5), head=(0, 0, 1.6))
    for s, k in (('l', 1), ('r', -1)):
        J.update({'clavicle_' + s: (.02 * k, 0, 1.45), 'upperarm_' + s: (.18 * k, 0, 1.45), 'lowerarm_' + s: (.18 * k, 0, 1.15), 'hand_' + s: (.18 * k, 0, .9), 'middle_01_' + s: (.18 * k, 0, .8),
                  'thigh_' + s: (.1 * k, 0, .92), 'calf_' + s: (.1 * k, 0, .5), 'foot_' + s: (.1 * k, 0, .08), 'ball_' + s: (.1 * k, -.13, .02)})
    R = {}
    for k, v in J.items(): R[k] = np.eye(4); R[k][:3, 3] = v
    feet = {s: np.array([(.1 * k + x, y, 0) for x in (-.04, .04) for y in (-.2, .06)]) for s, k in (('l', 1), ('r', -1))}
    return R, feet

def still(R, F=12): return {k: np.repeat(v[None], F, 0) for k, v in R.items()}
ON = lambda F: {'l': np.ones(F, bool), 'r': np.ones(F, bool)}

def test_mass_and_standing_weight():
    R, feet = skel(); b = Body(R, 70); assert abs(b.m.body_mass.sum() - 70) < 1e-3
    o = b.analyse(still(R), 30, feet, ON(12))
    assert np.allclose(o['grf'], [0, 0, 70 * G], atol=1e-3)
    assert np.allclose(o['cop'][:, :2], o['com'][:, :2], atol=1e-4)      # standing still: pressure sits under the centre of mass
    assert o['residual_force'].max() < 1 and o['residual_moment'].max() < 1 and (o['margin'] > 0).all()

def test_carried_load_adds_weight_and_back_moment():
    R, feet = skel(); b = Body(R, 70); on = np.ones(40, bool)
    a = b.analyse(still(R, 40), 30, feet, ON(40)); c = b.analyse(still(R, 40), 30, feet, ON(40), load=10, load_pts=on)
    assert np.allclose(c['grf'][20, 2] - a['grf'][20, 2], 10 * G, atol=.05); assert c['effort']['biceps_l'][20] >= a['effort']['biceps_l'][20]

def test_free_fall_needs_no_ground():
    R, feet = skel(); W = still(R, 30); t = np.arange(30) / 60
    for k in W: W[k][:, 2, 3] += 5 - .5 * G * t ** 2
    o = Body(R, 70).analyse(W, 60, feet, {s: np.zeros(30, bool) for s in 'lr'}, smooth=0)
    assert np.abs(o['grf'][5:-5]).max() < 1

def test_leaning_out_is_unbalanced_and_gets_corrected():
    R, feet = skel(); W = still(R, 40)
    for k in W:
        if k[:4] not in ('foot', 'ball'): W[k][:, 1, 3] -= .25
    o = Body(R, 70).analyse(W, 30, feet, ON(40)); assert (o['margin'] > 0).all()   # feet follow the rigid chain
    P = np.vstack([feet['l'], feet['r']])[:, :2]; cop = np.tile([0, -.3, 0.], (40, 1)); s = balance_shift(cop, [P] * 40, np.full(40, .9), 30, max_shift=.3)
    assert _margin(P, np.array([0, -.3])) < 0 and _margin(P, cop[20, :2] + s[20]) > 0
