"""Build a neutral adult reference human with MPFB (MakeHuman, CC0 output): skin, 53-bone rig, muscle shape keys, sports shorts.
usage: python body.py male|female out.blend"""
import sys, os, glob, math
import bpy, bmesh
import numpy as np
from mathutils import Vector

MUSCLE_TARGETS = {'quads': 'legs/{s}-upperleg-muscle-incr', 'calves': 'legs/{s}-lowerleg-muscle-incr', 'biceps': 'arms/{s}-upperarm-muscle-incr',
                  'deltoid': 'arms/{s}-upperarm-shoulder-muscle-incr', 'forearm': 'arms/{s}-lowerarm-muscle-incr'}


def build(sex='male', name='Human'):
    bpy.ops.wm.read_homefile(use_empty=True)
    import addon_utils
    if not addon_utils.enable('bl_ext.user_default.mpfb', default_set=True): raise SystemExit('MPFB extension missing: see README.md, Human layer, Install')
    from bl_ext.user_default.mpfb.services.humanservice import HumanService as H
    from bl_ext.user_default.mpfb.services.targetservice import TargetService as T
    from bl_ext.user_default.mpfb.services.locationservice import LocationService as L
    f = sex == 'female'
    hi = H._create_default_human_info_dict()
    hi.update(name=name, phenotype=dict(gender=0. if f else 1., age=.5, muscle=.68, weight=.5, proportions=.7, height=.5, cupsize=.45, firmness=.6, race=dict(asian=.33, caucasian=.34, african=.33)),
              rig='game_engine', eyes='high-poly.mhclo', eyebrows='eyebrow006.mhclo', eyelashes='eyelashes02.mhclo', teeth='teeth_base.mhclo', tongue='tongue01.mhclo',
              hair='ponytail01.mhclo' if f else 'short02.mhclo', targets=[], clothes=['elvs_crude_t-shirt_male.mhclo'] if f else [], skin_mhmat=f'young_caucasian_{sex}.mhmat',
              skin_material_type='ENHANCED_SSS', alternative_materials={}, color_adjustments={})
    rig = H.deserialize_from_dict(hi, H.get_default_deserialization_settings())
    body = next((o for o in bpy.data.objects if o.type == 'MESH' and len(o.data.vertices) > 13000), None)
    arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    root = L.get_mpfb_data('targets')
    for m, p in MUSCLE_TARGETS.items():
        for s in 'lr': T.load_target(body, os.path.join(root, p.format(s=s) + '.target.gz'), weight=0., name=f'mus_{m}_{s}')
    for s in ('torso/torso-muscle-dorsi-incr',): T.load_target(body, os.path.join(root, s + '.target.gz'), weight=0., name='mus_back')
    # skin: linear blend skinning collapses volume at bent joints -> volume-preserving deform + corrective smooth
    for m in body.modifiers:
        if m.type == 'ARMATURE': m.use_deform_preserve_volume = True
    shorts(body, arm)
    for o in bpy.data.objects: o['mb_status'] = 'PROTOTYPE-NOT-APPROVED'
    return arm, body


def shorts(body, arm):
    """fitted shorts cut from the body surface, so they deform with it"""
    o = body.copy(); o.data = body.data.copy(); o.name = body.name + '.shorts'; bpy.context.scene.collection.objects.link(o)
    M = arm.matrix_world; z = lambda b, t=0.: (M @ arm.data.bones[b].head_local.lerp(arm.data.bones[b].tail_local, t)).z
    top, bot = z('spine_01') + .015, z('thigh_l') - .55 * (z('thigh_l') - z('calf_l'))
    hand = abs((M @ arm.data.bones['upperarm_l'].head_local).x)
    gi = {g.index for g in o.vertex_groups if g.name.startswith(('pelvis', 'thigh', 'spine_01', 'calf'))}
    bodyg = o.vertex_groups.get('body')
    bm = bmesh.new(); bm.from_mesh(o.data); dl = bm.verts.layers.deform.active; W = body.matrix_world
    for h, up in ((top, 1), (bot, -1)):     # clean waist and hem lines
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=W.inverted() @ Vector((0, 0, h)), plane_no=Vector((0, 0, up)))
    ok = lambda v: bot - 1e-4 < (W @ v.co).z < top + 1e-4 and any(k in gi and w > .05 for k, w in v[dl].items()) and (bodyg is None or bodyg.index in v[dl])
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not ok(v)], context='VERTS'); bm.to_mesh(o.data); bm.free()
    mat = bpy.data.materials.new('shorts'); mat.use_nodes = True; b = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (.018, .03, .055, 1); b.inputs['Roughness'].default_value = .75
    o.data.materials.clear(); o.data.materials.append(mat)
    for p in o.data.polygons: p.material_index = 0
    for m in list(o.modifiers):
        if m.type == 'MASK': o.modifiers.remove(m)
    d = o.modifiers.new('offset', 'DISPLACE'); d.strength = .007; d.mid_level = 0
    return o


if __name__ == '__main__':
    arm, body = build(sys.argv[-2])
    print('OBJ', [(o.name, o.type, len(o.data.vertices) if o.type == 'MESH' else '', [m.type for m in o.modifiers]) for o in bpy.data.objects])
    print('KEYS', [k.name for k in body.data.shape_keys.key_blocks][-14:])
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[-1]))
