"""Render a solved motion: skin view or muscle-load view (colour = effort, arrows = ground force, dot = centre of pressure).
usage: MB_V2_WORK=... python demo.py human.blend solved.npz skin|load outdir start end step [--hdri f] [--res W H] [--spp n]"""
import sys, os, math, pathlib, argparse
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import bpy
import numpy as np
from mathutils import Vector
from pipeline.v2 import motion

a = argparse.ArgumentParser()
for x in ('blend', 'npz', 'view', 'out'): a.add_argument(x)
for x in ('start', 'end', 'step'): a.add_argument(x, type=int)
a.add_argument('--hdri'); a.add_argument('--res', type=int, nargs=2, default=(405, 720)); a.add_argument('--spp', type=int, default=16); a.add_argument('--seat', action='store_true'); a.add_argument('--no-shelf', action='store_true'); a.add_argument('--follow', action='store_true')
a.add_argument('--cam', type=float, nargs=3, default=(2.4, -3.2, 1.25)); a.add_argument('--lens', type=float, default=58)
a = a.parse_args()
bpy.ops.wm.open_mainfile(filepath=a.blend); s = bpy.context.scene; s.render.fps = 30; D = np.load(a.npz); N = len(D['com']); load = a.view == 'load'
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); body = next(o for o in bpy.data.objects if o.type == 'MESH' and o.data.shape_keys and 'mus_quads_l' in o.data.shape_keys.key_blocks and 'shorts' not in o.name)
W = {k[2:]: D[k].astype(float) for k in D.files if k.startswith('W_')}; motion.apply(arm, [{b: W[b][f] for b in W} for f in range(N)], 1)
eff = {k[2:]: D[k] for k in D.files if k.startswith('e_')}; from scipy.ndimage import gaussian_filter1d as gf
eff = {k: gf(np.clip(v, 0, 1), 1.2) for k, v in eff.items()}
# --- muscles bulge with computed effort (body and shorts share the shape keys)
drive = {f'mus_{m}_{x}': eff[f'{m}_{x}'] for m in ('quads', 'calves', 'biceps', 'deltoid') for x in 'lr'}; drive.update({f'mus_forearm_{x}': eff[f'biceps_{x}'] for x in 'lr'}, mus_back=eff['back'])
for o in bpy.data.objects:
    if o.type != 'MESH' or not o.data.shape_keys: continue
    for k, v in drive.items():
        kb = o.data.shape_keys.key_blocks.get(k)
        if kb:
            for f in range(N): kb.value = float(v[f]) * .85; kb.keyframe_insert('value', frame=f + 1)
i = [m.type for m in body.modifiers].index('ARMATURE'); cs = body.modifiers.new('skin', 'CORRECTIVE_SMOOTH'); cs.factor = .5; cs.iterations = 6; cs.rest_source = 'ORCO'; body.modifiers.move(len(body.modifiers) - 1, i + 1)


def mat(name, col, rough=.6, em=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    if em: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = em
    return m


def key(o, f, **k):
    for n, v in k.items(): setattr(o, n, v); o.keyframe_insert(n, frame=f)


def heat():
    """colour = sum over muscle groups of (region weight x effort)"""
    me = body.data; n = len(me.vertices); co = np.empty(n * 3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); no = np.empty(n * 3); me.vertices.foreach_get('normal', no); no = no.reshape(-1, 3)
    R = {b.name: np.array(b.head_local) for b in arm.data.bones}; vg = {g.index: g.name for g in body.vertex_groups}; g = {}
    for v in me.vertices:
        for e in v.groups: g.setdefault(vg[e.group], np.zeros(n))[v.index] = e.weight
    z = lambda k: g.get(k, np.zeros(n)); st = lambda x, lo, hi: np.clip((x - lo) / (hi - lo), 0, 1); reg = {}; front, rear = st(-no[:, 1], -.1, .5), st(no[:, 1], -.1, .5)
    for x in 'lr':
        t = st(co[:, 2], R['calf_' + x][2], R['thigh_' + x][2]); reg['quads_' + x] = z('thigh_' + x) * front * st(t, .06, .25) * st(1.05 - t, 0, .2); reg['hamstrings_' + x] = z('thigh_' + x) * rear * st(t, .05, .25) * st(.85 - t, 0, .15)
        side = st(co[:, 0] * (1 if x == 'l' else -1), -.01, .02); reg['glutes_' + x] = np.clip(z('thigh_' + x) + z('pelvis') * side, 0, 1) * rear * st(t, .8, .95)
        t = st(co[:, 2], R['foot_' + x][2], R['calf_' + x][2]); reg['calves_' + x] = z('calf_' + x) * rear * st(t, .3, .55)
        u = R['lowerarm_' + x] - R['upperarm_' + x]; t = (co - R['upperarm_' + x]) @ u / (u @ u); reg['deltoid_' + x] = np.clip(z('upperarm_' + x) + z('clavicle_' + x) * .5, 0, 1) * st(.45 - t, 0, .25); reg['biceps_' + x] = np.clip(z('upperarm_' + x) * st(t, .35, .5) + z('lowerarm_' + x) * .6, 0, 1)
    reg['back'] = np.clip(sum(z('spine_0%d' % q) for q in (1, 2, 3)) + z('pelvis') * .4, 0, 1) * rear
    m = mat('load', (.5, .5, .5), .55); nt = m.node_tree; L = nt.links; b = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); acc = None
    for k, w in reg.items():
        at = me.attributes.new('mu_' + k, 'FLOAT', 'POINT'); at.data.foreach_set('value', w.astype(np.float32)); an = nt.nodes.new('ShaderNodeAttribute'); an.attribute_name = 'mu_' + k
        mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; L.new(an.outputs['Fac'], mu.inputs[0])
        for f in range(N): mu.inputs[1].default_value = float(eff[k][f]); mu.inputs[1].keyframe_insert('default_value', frame=f + 1)
        mu.inputs[2].default_value = 0
        if acc: L.new(acc.outputs[0], mu.inputs[2])
        acc = mu
    r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .04; e[0].color = (.16, .22, .30, 1); e[1].position = .85; e[1].color = (.85, .03, .015, 1)
    q = e.new(.35); q.color = (.95, .55, .06, 1); L.new(acc.outputs[0], r.inputs[0]); L.new(r.outputs[0], b.inputs['Base Color']); L.new(r.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .25
    return m


# --- set
bpy.ops.mesh.primitive_plane_add(size=60); fl = bpy.context.object; fl.data.materials.append(mat('floor', (.05, .06, .075) if load else (.42, .40, .37), .7))
face = W['pelvis'][0][:3, :3] @ np.linalg.inv(D['R_pelvis'][:3, :3]) @ np.array([0, -1., 0]); face[2] = 0; face /= np.linalg.norm(face); side = np.array([-face[1], face[0], 0])
held = np.where(D['held'])[0]; hl, hr = (W['middle_01_' + x][:, :3, 3] for x in 'lr')
if len(held):
    w = float(np.median(np.linalg.norm(hl - hr, axis=1)[held])) - .05; H, dp = .24, .28; c = (hl + hr) / 2 - np.array([0, 0, H * .28]); c = gf(c, 1.0, axis=0); f0, f1 = held[0], held[-1]
    c[:, 2] = np.maximum(c[:, 2], H / 2); bpy.ops.mesh.primitive_cube_add(size=1); bx = bpy.context.object; bx.scale = (dp, w, H); bx.data.materials.append(mat('box', (.42, .25, .11), .85)); bv = bx.modifiers.new('b', 'BEVEL'); bv.width = .01
    rest_c = c[f0].copy(); rest_c[2] = H / 2; yaw = math.atan2(face[1], face[0])
    for f in range(N):
        t = min(max((f - f0) / 4, 0), 1) if f >= f0 else 0; p = rest_c if f < f0 else (rest_c * (1 - t) + c[f] * t if f <= f1 else c[f1]); key(bx, f + 1, location=p, rotation_euler=(0, 0, yaw))
    # shelf that receives the box
    if not a.no_shelf:
        top = c[f1, 2] - H / 2; dist = lambda v: v[..., :2] @ face[:2]
        low = [f for f in held if c[f, 2] - H / 2 < top + .02 and c[f, 2] < c[f1, 2] - .02]; near = max(max(dist(c[low])) + dp / 2 + .02 if low else -9, dist(c[f1]) - dp / 2 - .03); q = c[f1] + face * (near - dist(c[f1]) + .21)
        for sz, z in (((.42, w + .5, .03), top - .017),): bpy.ops.mesh.primitive_cube_add(size=1, location=(q[0], q[1], z), rotation=(0, 0, yaw)); o = bpy.context.object; o.scale = sz; o.data.materials.append(mat('shelf', (.3, .2, .12) if not load else (.12, .14, .17), .6))
        for y in (-1, 1):
            r_ = q + side * y * (w / 2 + .22); bpy.ops.mesh.primitive_cube_add(size=1, location=(r_[0] + face[0] * .15, r_[1] + face[1] * .15, top / 2 - .02), rotation=(0, 0, yaw)); o = bpy.context.object; o.scale = (.04, .04, top - .03); o.data.materials.append(bpy.data.materials['shelf'])
if a.seat:
    i = W['pelvis'][:, 2, 3].argmin(); p = W['pelvis'][i, :3, 3]; h = p[2] - .115; bpy.ops.mesh.primitive_cylinder_add(radius=.19, depth=.045, location=(p[0] - face[0] * .02, p[1] - face[1] * .02, h - .0225), vertices=64); bpy.context.object.data.materials.append(mat('stool', (.3, .2, .12) if not load else (.12, .14, .17), .5))
    bpy.ops.mesh.primitive_cylinder_add(radius=.03, depth=h - .04, location=(p[0] - face[0] * .02, p[1] - face[1] * .02, (h - .04) / 2)); bpy.context.object.data.materials.append(bpy.data.materials['stool'])
if load:
    m = heat(); body.data.materials.clear(); body.data.materials.append(m); body.data.polygons.foreach_set('material_index', np.zeros(len(body.data.polygons), np.int32))
    for o in bpy.data.objects:
        if o.type == 'MESH' and any(k in o.name for k in ('short02', 'eyebrow', 'eyelash', 'high-poly', 'ponytail')): o.data.materials.clear(); o.data.materials.append(mat('dark', (.08, .10, .13)))
        if 'shorts' in o.name: o.hide_render = True
    bpy.data.objects[body.name + '.shorts'].hide_render = False if body.name + '.shorts' in bpy.data.objects else None
    am = mat('arrow', (.10, .85, .35), .4, 1.5); bw = float(D['mass']) * 9.81
    for x in 'lr':
        me = bpy.data.meshes.new('ar'); V = []; Fc = []; n = 20
        for r, z in ((.014, 0), (.014, .82), (.036, .82), (.0005, 1)): V += [(r * math.cos(t), r * math.sin(t), z) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
        for k in range(3): Fc += [(k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j) for j in range(n)]
        me.from_pydata(V, [], Fc); o = bpy.data.objects.new('ar', me); s.collection.objects.link(o); me.materials.append(am); o.rotation_mode = 'QUATERNION'; F = gf(D['ff_' + x], 1., axis=0); C = D['fc_' + x]; last = np.zeros(3)
        for f in range(N):
            v = Vector(F[f]); L = v.length / bw * .75; last = C[f] if not np.isnan(C[f]).any() else last; key(o, f + 1, location=tuple(last), rotation_quaternion=v.to_track_quat('Z', 'Y') if L > .01 else (1, 0, 0, 0), scale=(1, 1, L) if L > .03 else (0, 0, 0))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.028); o = bpy.context.object; o.data.materials.append(mat('cop', (1, .85, .1), .4, 2.)); last = D['com'][0]
    for f in range(N): p = D['cop'][f]; g = not np.isnan(p).any(); last = p if g else last; key(o, f + 1, location=(last[0], last[1], .01), scale=(1, 1, .35) if g else (0, 0, 0))
# --- light, camera, render
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; bgn = w.node_tree.nodes['Background']
if a.hdri and not load: e = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(os.path.abspath(a.hdri)); w.node_tree.links.new(e.outputs[0], bgn.inputs[0]); bgn.inputs[1].default_value = .7
else: bgn.inputs[0].default_value = (.10, .13, .18, 1) if load else (.6, .65, .7, 1)
mid = D['com'][:, :3].mean(0); tgt = Vector((mid[0], mid[1], .88)); F, Sd = Vector(face), Vector(side); off = F * a.cam[0] + Sd * a.cam[1] + Vector((0, 0, a.cam[2] - .88))
for loc, en, sz in ((F * 2.2 + Sd * -1.2 + Vector((0, 0, 3)), 150, 1.4), (F * -2 + Sd * 2 + Vector((0, 0, 2.4)), 120, 1.)):
    l = bpy.data.objects.new('l', bpy.data.lights.new('l', 'AREA')); l.data.energy = en; l.data.size = sz; l.location = tgt * 1 + loc - Vector((0, 0, .88)); l.rotation_euler = (tgt - l.location).to_track_quat('-Z', 'Y').to_euler(); s.collection.objects.link(l)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(cam); s.camera = cam; cam.data.lens = a.lens; cam.location = tgt + off; cam.rotation_euler = (-off).to_track_quat('-Z', 'Y').to_euler()
if a.follow:
    p = gf(D['com'], 4, axis=0)
    for f in range(N): key(cam, f + 1, location=Vector((p[f, 0], p[f, 1], .88)) + off)
s.render.engine = 'CYCLES'; s.cycles.samples = a.spp; s.cycles.use_denoising = True; s.cycles.max_bounces = 5; s.render.resolution_x, s.render.resolution_y = a.res; s.render.resolution_percentage = 100; s.view_settings.view_transform = 'AgX'; s.render.use_persistent_data = True
for o in bpy.data.objects:
    for m in o.modifiers:
        if m.type == 'SUBSURF': m.render_levels = 1
os.makedirs(a.out, exist_ok=True)
for f in range(a.start, min(a.end, N) + 1, a.step):
    p = os.path.join(os.path.abspath(a.out), f'{a.view}_{f:04d}.png')
    if os.path.exists(p): continue
    s.frame_set(f); s.render.filepath = p; bpy.ops.render.render(write_still=True)
