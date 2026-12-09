import numpy as np
from pipeline.audio import synth
from pipeline.editing import subtitles
from pipeline.common.state import Stages, hash_inputs
from pipeline.voice.narrate import SR


def test_sfx_deterministic_and_bounded():
    cfg = {"sfx": [{"at": 1.0, "kind": k, "dur": 0.8} for k in ("engine", "creak", "fold", "tap", "ding", "crane", "thud", "clank", "chime")]}
    a, b = synth.build_sfx(cfg), synth.build_sfx(cfg)
    assert len(a) == 45 * SR and np.array_equal(a, b) and np.isfinite(a).all() and np.abs(a).max() < 4


def test_music_length_and_fades():
    m = synth.build_music({"music": {"bpm": 104}})
    assert len(m) == 45 * SR and abs(m[:100]).max() < 0.01 and abs(m[-100:]).max() < 0.01 and np.abs(m).max() <= 1.2


def test_chunks_cover_and_order():
    ch = subtitles.chunks("One *plank*. One heavy truck. Watch what happens.", 0.4, 4.0)
    assert abs(ch[0][0] - 0.4) < 1e-9 and abs(ch[-1][1] - 4.4) < 1e-6
    assert all(a[1] <= b[0] + 1e-9 for a, b in zip(ch, ch[1:]))
    assert all(len(c[2].split()) <= 5 for c in ch)
    assert " ".join(c[2] for c in ch) == "One *plank*. One heavy truck. Watch what happens."


def test_ass_highlight_balanced():
    assert subtitles._ass_text("A *big* idea") .count("&H002EB8F5") == 1
    assert subtitles._ass_text("*open").endswith("{\\c&H00FFFFFF&}")


def test_stage_resume(tmp_path):
    out = tmp_path / "o.txt"
    st = Stages(tmp_path)
    key = hash_inputs([tmp_path / "in.txt"], "v1")
    assert not st.is_done("x", key, [out])
    out.write_text("hi"); st.mark("x", key)
    assert Stages(tmp_path).is_done("x", key, [out])
    (tmp_path / "in.txt").write_text("changed")
    assert not Stages(tmp_path).is_done("x", hash_inputs([tmp_path / "in.txt"], "v1"), [out])
    out.unlink()
    assert not Stages(tmp_path).is_done("x", key, [out])
