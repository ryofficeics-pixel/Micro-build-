"""Run only where the `bpy` wheel is installed (the repo .venv)."""
import math
import pytest
bpy = pytest.importorskip("bpy")
from mathutils import Vector
from pipeline.blender import bl, characters as ch, props
from pipeline.animation import clips


@pytest.fixture(scope="module")
def trio():
    bl.reset_scene()
    arms = {n: ch.build_character(n, loc=(i * 2, 0, 0)) for i, n in enumerate(("Max", "Luna", "Bob"))}
    bpy.context.view_layer.update()
    return arms


def test_relative_heights_match_world_bible(trio):
    h = {n: ch.measure(a)["height"] for n, a in trio.items()}
    assert h["Luna"] / h["Max"] == pytest.approx(0.977, abs=0.005)
    assert h["Bob"] / h["Max"] == pytest.approx(0.954, abs=0.005)
    assert h["Max"] == pytest.approx(1.30, abs=0.013)


def test_rig_and_face_controls(trio):
    for n, a in trio.items():
        names = {b.name for b in a.data.bones}
        assert {"head", "eye.L", "pupil.R", "brow.L", "hand.R", "foot.L"} <= names
        keys = bpy.data.objects[f"{n}_mouth"].data.shape_keys.key_blocks
        assert {"smile", "open", "wide", "oo", "frown"} <= set(keys.keys())
        assert a["mb_status"] == "PROTOTYPE-NOT-APPROVED"


def test_canonical_materials_present(trio):
    hexes = {m.get("mb_hex") for m in bpy.data.materials if m.get("mb_hex")}
    assert {"#F5B82E", "#F07832", "#347FB7", "#4C9B58", "#F0F1ED"} <= hexes


@pytest.mark.parametrize("side", ["L", "R"])
def test_ik_reaches_target_within_1cm(trio, side):
    a = trio["Luna"]
    tgt = Vector((0.12 if side == "L" else -0.12, -0.12, 0.62))        # within arm length (stylised arms are short)
    assert clips.reach(a, side, tgt, 1) <= 0
    bpy.context.scene.frame_set(1)
    bpy.context.view_layer.update()
    wrist = a.pose.bones[f"hand.{side}"].head
    assert (wrist - tgt).length < 0.01


def test_plank_sag_shape_key():
    bl.reset_scene()
    coll = bl.ensure_collection("T")
    ob, drop = props.plank(coll, props.mats(), "p", -3.45, 3.45)
    assert drop(0.0, 0.5) == pytest.approx(-0.5) and drop(3.45, 0.5) == pytest.approx(0.0, abs=1e-9)
    ob.data.shape_keys.key_blocks["sag"].value = 0.5
    bpy.context.view_layer.update()
    bb = bl.world_bbox(ob)
    assert bb[0].z == pytest.approx(-0.14 - 0.5, abs=0.02)


def test_crane_tip_above_hook():
    bl.reset_scene()
    c = props.crane(bl.ensure_collection("T"), props.mats(), (4.4, -5.2, 0.0), 10.0)
    tip = props.crane_pose(c, (0.85, 0.0), 1)
    bpy.context.scene.frame_set(1); bpy.context.view_layer.update()
    w = c["boom"].matrix_world @ Vector((0, c["L"], 0))
    assert (Vector((w.x, w.y)) - Vector((0.85, 0.0))).length < 0.05 and w.z == pytest.approx(tip.z, abs=0.05)


def test_ik_reports_unreachable_target():
    bl.reset_scene()
    a = ch.build_character("Luna")
    assert clips.reach(a, "L", Vector((0.3, -0.6, 1.0)), 1) > 0.05
