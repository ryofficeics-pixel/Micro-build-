import copy, pytest
from pipeline.common import config as C


def test_output_contract():
    o = C.pipeline_config()["output"]
    assert (o["width"], o["height"], o["fps"], o["duration_s"], o["frames"]) == (1080, 1920, 30, 45, 1350)


def test_hook_totals():
    t = C.totals()
    assert (t["hook_s"], t["hook_frames"], t["total_s"], t["total_frames"]) == (3.0, 90, 48.0, 1440)
    assert t["body_frames"] == 1350 and C.totals({"fps": 30, "duration_s": 45, "frames": 1350})["total_frames"] == 1350


def test_modes_exist():
    for m in ("A", "B", "preview"):
        assert C.mode_config(m)["render_scale"] > 0
    with pytest.raises(KeyError):
        C.mode_config("Z")


def test_episode001_tiles_exactly():
    assert C.validate_episode(C.episode_config("episode-001")) == []


def _scenes(*frames):
    pos, out = 0, []
    for f in frames:
        out.append({"start_frame": pos, "frames": f}); pos += f
    return {"scene": out}


def test_validate_episode_ok():
    assert C.validate_episode(_scenes(450, 450, 450)) == []


def test_validate_episode_total_wrong():
    errs = C.validate_episode(_scenes(450, 450, 449))
    assert any("1349" in e and "1350" in e for e in errs)


def test_validate_episode_gap_detected():
    cfg = _scenes(600, 750)
    cfg["scene"][1]["start_frame"] = 610
    assert any("gap/overlap" in e for e in C.validate_episode(cfg))


def test_validate_episode_empty():
    assert C.validate_episode({}) == ["episode.toml has no [[scene]] entries"]
